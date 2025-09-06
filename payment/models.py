from django.db import models
from orders.models import Order

class Payment(models.Model):
    STATUS_CHOICES = [
        ('paid_to_account', 'Paid to Account'),
        ('not_paid_to_account', 'Not Paid to Account'),
        ('paid_cash', 'Paid Cash'),
        ('paid_installments', 'Paid in Installments'),
        ('rejected', 'Rejected'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('mpesa', 'Mpesa Code'),
    ]

    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES, default='mpesa')
    mpesa_code = models.CharField(max_length=100, blank=True, null=True, help_text="If payment method is M-Pesa, enter the transaction code.")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='not_paid_to_account')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment for Order #{self.order.order_number} - {self.get_status_display()}"
