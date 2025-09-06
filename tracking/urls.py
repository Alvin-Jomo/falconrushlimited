# tracking/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.track_order_form, name='track_form'),
    path('<str:order_number>/', views.track_order, name='track_order'),
]
