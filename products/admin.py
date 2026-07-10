from django.contrib import admin
from .models import Category, Allergen, Product, InventoryHistory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Allergen)
class AllergenAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "producer",
        "category",
        "price",
        "unit",
        "stock_quantity",
        "availability_status",
        "organic_certified",
        "is_surplus",
    )
    list_filter = (
        "category",
        "availability_status",
        "organic_certified",
        "is_surplus",
        "allergens",
    )
    search_fields = (
        "name",
        "description",
        "producer__business_name",
        "farm_origin",
    )
    filter_horizontal = ("allergens",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(InventoryHistory)
class InventoryHistoryAdmin(admin.ModelAdmin):
    list_display = ("product", "old_quantity", "new_quantity", "changed_at")
    search_fields = ("product__name",)
    readonly_fields = ("changed_at",)