from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("producer/register/", views.producer_register, name="producer_register"),
    path("customer/register/", views.customer_register, name="customer_register"),
    path("producer/dashboard/", views.producer_dashboard, name="producer_dashboard"),
    path("customer/dashboard/", views.customer_dashboard, name="customer_dashboard"),

    path(
        "login/",
        auth_views.LoginView.as_view(template_name="accounts/login.html"),
        name="login",
    ),

    path("logout/", views.logout_user, name="logout"),
]