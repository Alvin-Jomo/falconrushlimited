# core/models.py
from django.db import models
from django.contrib.auth.models import User

class CompanyInfo(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    map_embed_code = models.TextField(help_text="Embed code for map location")
    
    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    
    def __str__(self):
        return self.name

class Route(models.Model):
    REGION_CHOICES = [
        ('western', 'Western Region'),
        ('coastal', 'Coastal Region'),
    ]
    
    origin = models.CharField(max_length=100, default='Nairobi')
    destination = models.CharField(max_length=100)
    
    estimated_time = models.CharField(max_length=50)
    region = models.CharField(max_length=10, choices=REGION_CHOICES, default='western')
    
    def __str__(self):
        return f"{self.origin} to {self.destination}"

# core/models.py (or any appropriate app)
class City(models.Model):
    name = models.CharField(max_length=100, unique=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    region = models.CharField(max_length=20, choices=[
        ('nairobi', 'Nairobi'),
        ('western', 'Western Region'),
        ('coastal', 'Coastal Region'),
        ('central', 'Central Region'),
        ('rift', 'Rift Valley'),
        ('eastern', 'Eastern Region'),
        ('nyanza', 'Nyanza Region'),
    ])
    
    def __str__(self):
        return self.name