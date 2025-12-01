from django.shortcuts import render

# აქ დავწერე ის რაც shell - ში მიწერია

from yess.models import Product
from django.db.models import Q, F

Product.objects.filter(Q(price__gt = 50) | Q(quantity__lt = 10))
# ამან გამოიტანა:
#<QuerySet [<Product: TV - 300.0$>, <Product: Car - 6000.0$>, <Product: Big Toy - 150.0$>, <Product: Robot - 500.0$>, <Product: Xbox - 450.0$>, <Product: Keyboard - 250.0$>, <Product: Mouse - 80.0$>, <Product: Phone - 670.0$>, <Product: Wallet - 25.0$>]>

Product.objects.filter(Q(name__contains = "Phone") & Q(price__range = (100, 800))) 
# ამან გამოიტანა:
#<QuerySet [<Product: Phone - 670.0$>]>

Product.objects.filter(~Q(price__lt = 200))  
# ამან გამოიტანა:
#<QuerySet [<Product: TV - 300.0$>, <Product: Car - 6000.0$>, <Product: Robot - 500.0$>, <Product: Xbox - 450.0$>, <Product: Keyboard - 250.0$>, <Product: Phone - 670.0$>]>


Product.objects.update(price = F("price") + 10 )
# ყველა პროდუქტის ფასი გაიზარდა 10-ით


Product.objects.filter(price__gt = F('quantity'))
# ამან გამოიტანა:
# <QuerySet [<Product: TV - 310.0$>, <Product: Car - 6010.0$>, <Product: Big Toy - 160.0$>, <Product: Robot - 510.0$>, <Product: Toy - 25.0$>, <Product: Xbox - 460.0$>, <Product: Keyboard - 260.0$>, <Product: Mouse - 90.0$>, <Product: Phone - 680.0$>, <Product: Wallet - 35.0$>]>

Product.objects.update(quantity = F('quantity') + 1)
#ამის შემდეგ ყველა პროდუქტის რაოდენობა გაიზარდა 1-ით
