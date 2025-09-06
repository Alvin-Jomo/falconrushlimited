# payment/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('create/<int:order_id>/', views.create_payment, name='create_payment'),
    path('success/', views.payment_success, name='payment_success'),
    path('webhook/', views.payment_webhook, name='payment_webhook'),
]