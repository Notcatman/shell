from django.shortcuts import render

# აქ დავწერე ის რაც shell - ში მიწერია

from yess.models import Product
from django.db.models import Q, F

Product.objects.filter(Q(price__gt = 50) | Q(quantity__lt = 10))
# ამან გამოიტანა:
#<QuerySet [<Product: TV - 300.0$>, <Product: Car - 6000.0$>, <Product: Big Toy - 150.0$>, <Product: Robot - 500.0$>, <Product: Xbox - 450.0$>, <Product: Keyboard - 250.0$>, <Product: Mouse - 80.0$>, <Product: Phone - 670.0$>, <Product: Wallet - 25.0$>]>

