from django.db import models
from user.models import User

class Address(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="addresses"
    )

    ADDRESS_TYPES = (
        ("shipping", "Shipping Address"),
        ("billing", "Billing Address"),
    )

    first_name = models.CharField(max_length=255, null=False, blank=False)
    last_name = models.CharField(max_length=255, null=False, blank=False)
    company = models.CharField(max_length=255, null=True, blank=True)
    phone = models.CharField(max_length=10, null=False, blank=False)
    country = models.CharField(max_length=255, null=False, blank=False)
    address = models.CharField(max_length=255, null=False, blank=False)
    adress_more_info = models.CharField(max_length=255, null=True, blank=True)
    city = models.CharField(max_length=255, null=False, blank=False)
    state = models.CharField(max_length=255, null=False, blank=False)
    pincode = models.CharField(max_length=10, null=False, blank=False)

    addres_type = models.CharField(
        max_length=20,
        choices=ADDRESS_TYPES,
        default="shipping"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.addres_type}"
