from django.urls import path
from . import views

urlpatterns = [
    path("checkout/", views.checkout, name="checkout"),
    path("orders/success/<int:order_id>/", views.order_success, name="order_success"),
    path("customer/orders/", views.customer_orders, name="customer_orders"),
    path("producer/orders/", views.producer_orders, name="producer_orders"),
    path(
        "producer/orders/<int:suborder_id>/update/",
        views.producer_order_update_status,
        name="producer_order_update_status",
    ),
]