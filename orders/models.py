# orders/models.py
from django.db import models
from django.contrib.auth.models import User
from core.models import Route

class Order(models.Model):
    ORDER_STATUS = (
        ('pending', 'Pending'),
        ('picked_up', 'Picked Up'),
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    )
    
    order_number = models.CharField(max_length=15, unique=True)
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    pickup_address = models.TextField()
    delivery_address = models.TextField()
    package_description = models.TextField()
    package_weight = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # Add this field if missing
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default='pending')
    route = models.ForeignKey(Route, on_delete=models.SET_NULL, null=True, blank=True)
    estimated_delivery = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.order_number
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            # Generate order number if not set
            import random
            import string
            self.order_number = 'TS' + ''.join(random.choices(string.digits, k=8))
        
        super().save(*args, **kwargs)