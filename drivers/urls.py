# drivers/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.driver_dashboard, name='driver_dashboard'),
    path('update-location/', views.update_location, name='update_location'),
    path('update-status/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('accept-order/<int:order_id>/', views.accept_order, name='accept_order'),  # Add this line
]