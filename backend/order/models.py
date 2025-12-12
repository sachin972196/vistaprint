from django.db import models
from user.models import User
from address.models import Address
from cart.models import Cart

# Create your models here.

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=False, null=False, related_name="user_order")
    address = models.ForeignKey(Address, on_delete=models.CASCADE, blank=False, null=False, related_name="user_address")
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, blank=False, null=False, related_name="user_product" )

    def __str__(self):
        return f"{self.user}-{self.address}-{self.cart}"
