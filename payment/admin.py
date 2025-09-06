from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'order',
        'amount',
        'status',
        'payment_method',
        'mpesa_code',
        'created_at',
        'updated_at',
    )
    list_filter = ('status', 'payment_method', 'created_at', 'updated_at')
    search_fields = ('order__order_number', 'mpesa_code')
    ordering = ('-created_at',)

    def get_readonly_fields(self, request, obj=None):
        """
        Make mpesa_code readonly if payment method is Cash.
        """
        if obj and obj.payment_method == 'cash':
            return self.readonly_fields + ('mpesa_code',)
        return self.readonly_fields
