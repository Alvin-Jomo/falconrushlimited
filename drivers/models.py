# drivers/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Driver(models.Model):
    VEHICLE_TYPES = [
        ('bike', 'Motor Bike'),
        ('van', 'Van'),
        ('truck', 'Truck'),
        ('pickup', 'Pickup Truck'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    license_number = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=50, choices=VEHICLE_TYPES)
    vehicle_registration = models.CharField(max_length=20)
    capacity_kg = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    is_available = models.BooleanField(default=True)
    current_location = models.CharField(max_length=200, blank=True, null=True)  # Changed to location description
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.vehicle_type} ({self.vehicle_registration})"

class Assignment(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE)
    assigned_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        unique_together = ['driver', 'order']
    
    def __str__(self):
        return f"{self.driver} - Order #{self.order.order_number}"