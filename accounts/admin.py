from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, ProducerProfile, CustomerProfile


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("email", "username", "role", "phone", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("email", "username", "phone")
    ordering = ("email",)

    fieldsets = UserAdmin.fieldsets + (
        ("Marketplace role", {"fields": ("role", "phone")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Marketplace role", {"fields": ("email", "role", "phone")}),
    )


@admin.register(ProducerProfile)
class ProducerProfileAdmin(admin.ModelAdmin):
    list_display = ("business_name", "contact_name", "postcode", "verified")
    search_fields = ("business_name", "contact_name", "postcode")


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "postcode", "accepted_terms")
    search_fields = ("full_name", "postcode")