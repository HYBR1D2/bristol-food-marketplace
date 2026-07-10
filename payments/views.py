import uuid
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from orders.models import ProducerSubOrder
from .models import Settlement


@login_required
def producer_settlements(request):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    settlements = request.user.producer_profile.settlements.all().order_by("-created_at")

    return render(request, "payments/producer_settlements.html", {"settlements": settlements})


@login_required
def generate_my_settlement(request):
    if not request.user.is_producer():
        return redirect("marketplace_home")

    today = timezone.now().date()
    week_end = today
    week_start = today - timedelta(days=7)

    delivered_suborders = ProducerSubOrder.objects.filter(
        producer=request.user.producer_profile,
        status=ProducerSubOrder.Status.DELIVERED,
        created_at__date__gte=week_start,
        created_at__date__lte=week_end,
    )

    total_orders_value = sum(
        (suborder.subtotal for suborder in delivered_suborders),
        Decimal("0.00")
    )

    commission_deducted = (total_orders_value * Decimal("0.05")).quantize(Decimal("0.01"))
    producer_payment_amount = (total_orders_value * Decimal("0.95")).quantize(Decimal("0.01"))

    Settlement.objects.create(
        producer=request.user.producer_profile,
        week_start=week_start,
        week_end=week_end,
        total_orders_value=total_orders_value,
        commission_deducted=commission_deducted,
        producer_payment_amount=producer_payment_amount,
        status=Settlement.Status.PROCESSED,
        reference="SET-" + uuid.uuid4().hex[:10].upper(),
    )

    return redirect("producer_settlements")