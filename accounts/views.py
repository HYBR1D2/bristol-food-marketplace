from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import ProducerRegistrationForm, CustomerRegistrationForm


def producer_register(request):
    if request.method == "POST":
        form = ProducerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("producer_dashboard")
    else:
        form = ProducerRegistrationForm()

    return render(request, "accounts/producer_register.html", {"form": form})


def customer_register(request):
    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("customer_dashboard")
    else:
        form = CustomerRegistrationForm()

    return render(request, "accounts/customer_register.html", {"form": form})


@login_required
def producer_dashboard(request):
    return render(request, "accounts/producer_dashboard.html")


@login_required
def customer_dashboard(request):
    return render(request, "accounts/customer_dashboard.html")

def logout_user(request):
    logout(request)
    return redirect("marketplace_home")