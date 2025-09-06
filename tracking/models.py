# tracking/models.py
from django.db import models
from orders.models import Order

class LocationUpdate(models.Model):
    SOURCE_CHOICES = [
        ('driver', 'Driver Update'),
        ('system', 'System Tracking'),
        ('scan', 'Scan Point'),
    ]
    
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='location_updates')
    location_description = models.CharField(max_length=200)  # Changed to description instead of city
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='system')
    timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.get_source_display()} at {self.location_description} for Order #{self.order.order_number} at {self.timestamp}"