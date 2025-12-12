from django.db import models

# Create your models here.

from django.db import models
from user.models import User
from product.models import Product

class Cart(models.Model):
    user =  models.ForeignKey(User , on_delete=models.CASCADE , blank=False, null=False, related_name="user_cart")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, blank=False, null=False, related_name="user_cart_product")
    

    def __str__(self):
        return f"{self.user}-{self.product}"
    
class SizeAndUnit(models.Model):
    cart_product = models.ForeignKey(Cart, on_delete=models.CASCADE, blank=False, null=False, related_name="cart_size_unit")
    unit = models.CharField(max_length=50, blank=False, null=False)
    size = models.CharField(max_length=100,blank=False, null=False)

    def __str__(self):
        return f"{self.cart_product}-{self.unit}-{self.size}"

 


    



