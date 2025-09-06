# orders/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_order, name='create_order'),
    path('', views.order_list, name='order_list'),
    path('<int:order_id>/', views.order_detail, name='order_detail'),
    path('<int:order_id>/delete/', views.delete_order, name='delete_order'),
    path('<int:order_id>/update-status/', views.update_order_status, name='update_order_status'),
]