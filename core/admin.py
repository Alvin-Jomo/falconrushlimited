# core/admin.py
from django.contrib import admin
from .models import CompanyInfo, Service, Route
from django.utils.html import format_html

@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'image_tag', 'description']
    search_fields = ['name', 'description']

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" height="60" style="object-fit:cover; border-radius:5px;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'

    
@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ['origin', 'destination',  'region']
    list_filter = ['origin', 'destination', 'region']
    fields = ['origin', 'destination', 'estimated_time', 'region']