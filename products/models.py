from django.db import models
from django.utils.text import slugify
from accounts.models import ProducerProfile


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Allergen(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    class AvailabilityStatus(models.TextChoices):
        IN_SEASON = "IN_SEASON", "In Season"
        AVAILABLE = "AVAILABLE", "Available"
        YEAR_ROUND = "YEAR_ROUND", "Available Year-Round"
        OUT_OF_SEASON = "OUT_OF_SEASON", "Out of Season"
        UNAVAILABLE = "UNAVAILABLE", "Unavailable"

    producer = models.ForeignKey(
        ProducerProfile,
        on_delete=models.CASCADE,
        related_name="products"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, blank=True)
    description = models.TextField()

    price = models.DecimalField(max_digits=8, decimal_places=2)
    unit = models.CharField(max_length=50, help_text="Example: kg, litre, dozen, item")
    stock_quantity = models.DecimalField(max_digits=10, decimal_places=2)

    availability_status = models.CharField(
        max_length=30,
        choices=AvailabilityStatus.choices,
        default=AvailabilityStatus.AVAILABLE
    )

    season_start = models.CharField(max_length=50, blank=True, help_text="Example: June")
    season_end = models.CharField(max_length=50, blank=True, help_text="Example: August")

    harvest_date = models.DateField(null=True, blank=True)
    best_before_date = models.DateField(null=True, blank=True)

    organic_certified = models.BooleanField(default=False)
    allergens = models.ManyToManyField(Allergen, blank=True)
    allergen_notes = models.TextField(blank=True)

    farm_origin = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    is_surplus = models.BooleanField(default=False)
    surplus_discount_percentage = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def is_visible_to_customers(self):
        return (
            self.stock_quantity > 0
            and self.availability_status in [
                self.AvailabilityStatus.IN_SEASON,
                self.AvailabilityStatus.AVAILABLE,
                self.AvailabilityStatus.YEAR_ROUND,
            ]
        )

    @property
    def food_miles_from_bristol_centre(self):
        producer_postcode = self.producer.postcode.upper().replace(" ", "")

        distances = {
            "BS14DJ": 1.2,
            "BS107AB": 8.5,
            "BS159JG": 2.0,
        }

        return distances.get(producer_postcode, 20.0)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = f"{base_slug}-{self.producer.id}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.producer.business_name}"


class InventoryHistory(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="inventory_history"
    )
    old_quantity = models.DecimalField(max_digits=10, decimal_places=2)
    new_quantity = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.CharField(max_length=255, blank=True)
    changed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Inventory history"

    def __str__(self):
        return f"{self.product.name}: {self.old_quantity} → {self.new_quantity}"