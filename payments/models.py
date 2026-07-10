from decimal import Decimal
from django.db import models
from accounts.models import ProducerProfile


class Settlement(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending Bank Transfer"
        PROCESSED = "PROCESSED", "Processed"

    producer = models.ForeignKey(
        ProducerProfile,
        on_delete=models.CASCADE,
        related_name="settlements"
    )
    week_start = models.DateField()
    week_end = models.DateField()
    total_orders_value = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    commission_deducted = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    producer_payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    reference = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.producer.business_name} settlement {self.week_start} to {self.week_end}"