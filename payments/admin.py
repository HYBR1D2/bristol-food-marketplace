from django.contrib import admin
from .models import Settlement


@admin.register(Settlement)
class SettlementAdmin(admin.ModelAdmin):
    list_display = (
        "producer",
        "week_start",
        "week_end",
        "total_orders_value",
        "commission_deducted",
        "producer_payment_amount",
        "status",
        "reference",
        "created_at",
    )
    search_fields = ("producer__business_name", "reference")
    list_filter = ("status", "week_start", "week_end")