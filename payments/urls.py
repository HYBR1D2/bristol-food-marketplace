from django.urls import path
from . import views

urlpatterns = [
    path("producer/settlements/", views.producer_settlements, name="producer_settlements"),
    path("producer/settlements/generate/", views.generate_my_settlement, name="generate_my_settlement"),
]