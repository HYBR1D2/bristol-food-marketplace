from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        PRODUCER = "PRODUCER", "Producer"
        ADMIN = "ADMIN", "Admin"

    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER
    )
    phone = models.CharField(max_length=30, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def is_customer(self):
        return self.role == self.Role.CUSTOMER

    def is_producer(self):
        return self.role == self.Role.PRODUCER


class ProducerProfile(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="producer_profile"
    )
    business_name = models.CharField(max_length=255)
    contact_name = models.CharField(max_length=255)
    business_address = models.TextField()
    postcode = models.CharField(max_length=20)
    verified = models.BooleanField(default=True)

    def __str__(self):
        return self.business_name


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="customer_profile"
    )
    full_name = models.CharField(max_length=255)
    delivery_address = models.TextField()
    postcode = models.CharField(max_length=20)
    accepted_terms = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name