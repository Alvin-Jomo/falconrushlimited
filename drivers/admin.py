# drivers/admin.py
from django.contrib import admin
from .models import Driver, Assignment
# Remove LocationUpdate import

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['user', 'vehicle_type', 'vehicle_registration', 'is_available', 'last_updated']
    list_filter = ['is_available', 'vehicle_type', 'last_updated']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'vehicle_registration', 'license_number']
    readonly_fields = ['last_updated']

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['driver', 'order', 'assigned_at', 'completed_at']
    list_filter = ['assigned_at', 'completed_at']
    search_fields = ['driver__user__username', 'order__order_number']
    readonly_fields = ['assigned_at']

# Remove the LocationUpdateAdmin class