from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from products.models import Product
from .models import Cart, CartItem


def get_customer_cart(user):
    cart, created = Cart.objects.get_or_create(customer=user.customer_profile)
    return cart


@login_required
def cart_detail(request):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    cart = get_customer_cart(request.user)

    return render(request, "cart/cart_detail.html", {"cart": cart})


@login_required
def add_to_cart(request, product_id):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    product = get_object_or_404(Product, id=product_id)

    if not product.is_visible_to_customers:
        return redirect("marketplace_home")

    cart = get_customer_cart(request.user)

    quantity = Decimal(request.POST.get("quantity", "1"))

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={"quantity": quantity},
    )

    if not created:
        item.quantity += quantity
        item.save()

    return redirect("cart_detail")


@login_required
def update_cart_item(request, item_id):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__customer=request.user.customer_profile,
    )

    quantity = Decimal(request.POST.get("quantity", "1"))

    if quantity <= 0:
        item.delete()
    else:
        item.quantity = quantity
        item.save()

    return redirect("cart_detail")


@login_required
def remove_cart_item(request, item_id):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__customer=request.user.customer_profile,
    )
    item.delete()

    return redirect("cart_detail")