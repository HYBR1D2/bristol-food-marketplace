from decimal import Decimal

from django.db import models
from django.utils import timezone

from accounts.models import CustomerProfile, ProducerProfile
from products.models import Product


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        CANCELLED = "CANCELLED", "Cancelled"
        COMPLETED = "COMPLETED", "Completed"

    customer = models.ForeignKey(
        CustomerProfile,
        on_delete=models.PROTECT,
        related_name="orders"
    )
    order_number = models.CharField(max_length=30, unique=True)
    delivery_address = models.TextField()
    delivery_postcode = models.CharField(max_length=20)
    delivery_date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    producer_total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_totals(self):
        self.subtotal = sum((item.line_total for item in self.items.all()), Decimal("0.00"))
        self.commission_amount = (self.subtotal * Decimal("0.05")).quantize(Decimal("0.01"))
        self.producer_total = (self.subtotal * Decimal("0.95")).quantize(Decimal("0.01"))
        self.total_amount = self.subtotal

    def __str__(self):
        return self.order_number


class ProducerSubOrder(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        READY = "READY", "Ready for Collection/Delivery"
        DELIVERED = "DELIVERED", "Delivered"

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="suborders"
    )
    producer = models.ForeignKey(
        ProducerProfile,
        on_delete=models.PROTECT,
        related_name="suborders"
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    producer_payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_totals(self):
        self.subtotal = sum((item.line_total for item in self.items.all()), Decimal("0.00"))
        self.commission_amount = (self.subtotal * Decimal("0.05")).quantize(Decimal("0.01"))
        self.producer_payment_amount = (self.subtotal * Decimal("0.95")).quantize(Decimal("0.01"))

    def __str__(self):
        return f"{self.order.order_number} - {self.producer.business_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )
    suborder = models.ForeignKey(
        ProducerSubOrder,
        on_delete=models.CASCADE,
        related_name="items"
    )
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    product_name = models.CharField(max_length=255)
    producer_name = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=50)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    @property
    def line_total(self):
        if self.unit_price is None or self.quantity is None:
            return Decimal("0.00")
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"


class OrderStatusHistory(models.Model):
    suborder = models.ForeignKey(
        ProducerSubOrder,
        on_delete=models.CASCADE,
        related_name="status_history"
    )
    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)
    note = models.TextField(blank=True)
    changed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name_plural = "Order status history"

    def __str__(self):
        return f"{self.suborder} changed to {self.new_status}"