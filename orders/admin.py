from django.contrib import admin
from .models import Order, ProducerSubOrder, OrderItem, OrderStatusHistory


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("line_total",)


class ProducerSubOrderInline(admin.TabularInline):
    model = ProducerSubOrder
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "order_number",
        "customer",
        "delivery_date",
        "status",
        "subtotal",
        "commission_amount",
        "producer_total",
        "created_at",
    )
    search_fields = ("order_number", "customer__full_name", "customer__user__email")
    list_filter = ("status", "delivery_date", "created_at")
    inlines = [OrderItemInline, ProducerSubOrderInline]


@admin.register(ProducerSubOrder)
class ProducerSubOrderAdmin(admin.ModelAdmin):
    list_display = (
        "order",
        "producer",
        "status",
        "subtotal",
        "commission_amount",
        "producer_payment_amount",
        "created_at",
    )
    search_fields = ("order__order_number", "producer__business_name")
    list_filter = ("status", "created_at")


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        "order",
        "suborder",
        "product_name",
        "producer_name",
        "quantity",
        "unit_price",
        "line_total",
    )
    search_fields = ("product_name", "producer_name", "order__order_number")


@admin.register(OrderStatusHistory)
class OrderStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ("suborder", "old_status", "new_status", "changed_at")
    search_fields = ("suborder__order__order_number", "suborder__producer__business_name")