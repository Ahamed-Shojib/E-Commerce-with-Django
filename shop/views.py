from django.shortcuts import render
from datetime import datetime
from django.utils import timezone

from shop.models import NewProduct

def homepage(request):
    # Create timezone-aware datetime for countdown
    deal_end_time = timezone.make_aware(datetime(2025, 8, 20, 18, 0, 0))
    products = NewProduct.objects.all()
    return render(request, "shop/index.html", {"deal_end_time": deal_end_time, "products": products})


def NewProducts(request):
    products = NewProduct.objects.all()
    return render(request, "shop/NewProduct.html", {"products": products})