# orders/forms.py
from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['pickup_address', 'delivery_address', 'package_description', 'package_weight', 'notes']
        widgets = {
            'pickup_address': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter complete pickup address'}),
            'delivery_address': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter complete delivery address'}),
            'package_description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe your package contents'}),
            'notes': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Any special instructions?'}),
        }
        labels = {
            'package_weight': 'Package Weight (kg)',
        }

class OrderUpdateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['status', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 2}),
        }