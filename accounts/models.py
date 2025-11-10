from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        CUSTOMER = 'CUSTOMER', 'Customer'
        PARTNER = 'PARTNER', 'Partner'
        DELIVERY = 'DELIVERY', 'Delivery Boy'
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CUSTOMER)

    def is_customer(self): return self.role == self.Roles.CUSTOMER
    def is_partner(self): return self.role == self.Roles.PARTNER
    def is_delivery(self): return self.role == self.Roles.DELIVERY
