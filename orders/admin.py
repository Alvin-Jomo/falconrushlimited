# orders/admin.py
from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer', 'package_description', 'package_weight', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'route']
    search_fields = ['order_number', 'customer__username', 'package_description']
    readonly_fields = ['order_number', 'created_at', 'updated_at']
    list_editable = ['status']
    actions = ['mark_as_delivered', 'mark_as_in_transit']
    
    def mark_as_delivered(self, request, queryset):
        queryset.update(status='delivered')
        self.message_user(request, "Selected orders marked as delivered.")
    mark_as_delivered.short_description = "Mark selected orders as delivered"
    
    def mark_as_in_transit(self, request, queryset):
        queryset.update(status='in_transit')
        self.message_user(request, "Selected orders marked as in transit.")
    mark_as_in_transit.short_description = "Mark selected orders as in transit"

# Register the model using the admin.site.register method
admin.site.register(Order, OrderAdmin)