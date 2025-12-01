from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Product(models.Model):
    name = models.CharField(max_length=300, null=False)
    price = models.FloatField(null=False, validators=[MaxValueValidator(9999), MinValueValidator(1)])
    quantity = models.IntegerField(null=False, validators=[MaxValueValidator(9999), MinValueValidator(1)])
    
    def __str__(self):
        return f"{self.name} - {self.price}$"
    
    
