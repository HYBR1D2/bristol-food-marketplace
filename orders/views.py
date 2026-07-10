import uuid
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render, get_object_or_404
from django.utils import timezone

from cart.models import Cart
from .models import Order, ProducerSubOrder, OrderItem


def mock_payment_process(amount):
    return {
        "success": True,
        "transaction_reference": "MOCK-" + uuid.uuid4().hex[:10].upper()
    }


@login_required
def checkout(request):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    cart = get_object_or_404(Cart, customer=request.user.customer_profile)

    if not cart.items.exists():
        return redirect("cart_detail")

    minimum_delivery_date = timezone.now().date() + timedelta(days=2)

    if request.method == "POST":
        delivery_date = request.POST.get("delivery_date")

        if not delivery_date:
            return render(
                request,
                "orders/checkout.html",
                {
                    "cart": cart,
                    "minimum_delivery_date": minimum_delivery_date,
                    "error": "Please select a delivery date.",
                },
            )

        if delivery_date < str(minimum_delivery_date):
            return render(
                request,
                "orders/checkout.html",
                {
                    "cart": cart,
                    "minimum_delivery_date": minimum_delivery_date,
                    "error": "Delivery date must be at least 48 hours from today.",
                },
            )

        payment_result = mock_payment_process(cart.total_price)

        if not payment_result["success"]:
            return render(
                request,
                "orders/checkout.html",
                {
                    "cart": cart,
                    "minimum_delivery_date": minimum_delivery_date,
                    "error": "Payment failed. Please try again.",
                },
            )

        order = Order.objects.create(
            customer=request.user.customer_profile,
            order_number="ORD-" + uuid.uuid4().hex[:8].upper(),
            delivery_address=request.user.customer_profile.delivery_address,
            delivery_postcode=request.user.customer_profile.postcode,
            delivery_date=delivery_date,
            status=Order.Status.PAID,
        )

        suborders_by_producer = {}

        for cart_item in cart.items.select_related("product", "product__producer"):
            producer = cart_item.product.producer

            if producer.id not in suborders_by_producer:
                suborder = ProducerSubOrder.objects.create(
                    order=order,
                    producer=producer,
                    status=ProducerSubOrder.Status.PENDING,
                )
                suborders_by_producer[producer.id] = suborder

            suborder = suborders_by_producer[producer.id]

            OrderItem.objects.create(
                order=order,
                suborder=suborder,
                product=cart_item.product,
                product_name=cart_item.product.name,
                producer_name=cart_item.product.producer.business_name,
                quantity=cart_item.quantity,
                unit=cart_item.product.unit,
                unit_price=cart_item.product.price,
            )

            cart_item.product.stock_quantity -= cart_item.quantity
            cart_item.product.save()

        for suborder in order.suborders.all():
            suborder.calculate_totals()
            suborder.save()

        order.calculate_totals()
        order.save()

        cart.items.all().delete()

        return redirect("order_success", order_id=order.id)

    return render(
        request,
        "orders/checkout.html",
        {
            "cart": cart,
            "minimum_delivery_date": minimum_delivery_date,
        },
    )


@login_required
def order_success(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user.customer_profile,
    )

    return render(request, "orders/order_success.html", {"order": order})

@login_required
def producer_orders(request):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    suborders = request.user.producer_profile.suborders.all().order_by(
        "order__delivery_date",
        "-created_at"
    )

    return render(request, "orders/producer_orders.html", {"suborders": suborders})

@login_required
def producer_order_update_status(request, suborder_id):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    suborder = get_object_or_404(
        ProducerSubOrder,
        id=suborder_id,
        producer=request.user.producer_profile
    )

    if request.method == "POST":
        old_status = suborder.status
        new_status = request.POST.get("status")
        note = request.POST.get("note", "")

        valid_statuses = [
            ProducerSubOrder.Status.PENDING,
            ProducerSubOrder.Status.CONFIRMED,
            ProducerSubOrder.Status.READY,
            ProducerSubOrder.Status.DELIVERED,
        ]

        if new_status in valid_statuses:
            suborder.status = new_status
            suborder.save()

            from .models import OrderStatusHistory
            OrderStatusHistory.objects.create(
                suborder=suborder,
                old_status=old_status,
                new_status=new_status,
                note=note,
            )

        return redirect("producer_orders")

    return render(request, "orders/update_status.html", {"suborder": suborder})

@login_required
def customer_orders(request):
    if not request.user.is_customer():
        return redirect("marketplace_home")

    orders = request.user.customer_profile.orders.all().order_by("-created_at")

    return render(request, "orders/customer_orders.html", {"orders": orders})