from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ProductForm
from .models import Product, Category


@login_required
def producer_products(request):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    products = Product.objects.filter(
        producer=request.user.producer_profile
    ).order_by("-created_at")

    return render(request, "products/producer_products.html", {"products": products})


@login_required
def producer_product_add(request):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.producer = request.user.producer_profile
            product.farm_origin = request.user.producer_profile.business_name
            product.save()
            form.save_m2m()
            return redirect("producer_products")
    else:
        form = ProductForm()

    return render(request, "products/product_form.html", {"form": form, "title": "Add Product"})


@login_required
def producer_product_edit(request, product_id):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    product = get_object_or_404(
        Product,
        id=product_id,
        producer=request.user.producer_profile
    )

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect("producer_products")
    else:
        form = ProductForm(instance=product)

    return render(request, "products/product_form.html", {"form": form, "title": "Edit Product"})


def marketplace_home(request):
    categories = Category.objects.all().order_by("name")

    products = Product.objects.filter(
        stock_quantity__gt=0,
        availability_status__in=[
            Product.AvailabilityStatus.IN_SEASON,
            Product.AvailabilityStatus.AVAILABLE,
            Product.AvailabilityStatus.YEAR_ROUND,
        ],
    ).order_by("-created_at")

    category_slug = request.GET.get("category")
    search_query = request.GET.get("q")
    organic = request.GET.get("organic")

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(producer__business_name__icontains=search_query)
        )

    if organic == "1":
        products = products.filter(organic_certified=True)

    return render(
        request,
        "products/marketplace_home.html",
        {
            "products": products,
            "categories": categories,
            "search_query": search_query or "",
            "selected_category": category_slug or "",
            "organic": organic or "",
        },
    )