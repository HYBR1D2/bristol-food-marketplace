from django.urls import path
from . import views

urlpatterns = [
    path("", views.marketplace_home, name="marketplace_home"),
    path("producer/products/", views.producer_products, name="producer_products"),
    path("producer/products/add/", views.producer_product_add, name="producer_product_add"),
    path("producer/products/<int:product_id>/edit/", views.producer_product_edit, name="producer_product_edit"),
]