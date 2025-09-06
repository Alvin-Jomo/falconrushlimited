# orders/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import random
import string
from .models import Order
from .forms import OrderForm, OrderUpdateForm

@login_required
def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.customer = request.user
            
            # Generate unique order number
            order.order_number = 'TS' + ''.join(random.choices(string.digits, k=9))
            
            order.save()
            messages.success(request, f'Order created successfully! Your tracking number is: {order.order_number}')
            return redirect('order_detail', order_id=order.id)
    else:
        form = OrderForm()
    
    return render(request, 'orders/create_order.html', {'form': form})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    # Check if user can edit this order (only pending orders can be edited)
    can_edit = order.status == 'pending'
    
    if request.method == 'POST' and can_edit:
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'Order updated successfully!')
            return redirect('order_detail', order_id=order.id)
    else:
        form = OrderForm(instance=order)
    
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'form': form,
        'can_edit': can_edit
    })

@login_required
def order_list(request):
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
def delete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    # Only allow deletion of pending orders
    if order.status != 'pending':
        messages.error(request, 'You can only delete orders that are still pending.')
        return redirect('order_list')
    
    if request.method == 'POST':
        order_number = order.order_number
        order.delete()
        messages.success(request, f'Order #{order_number} has been deleted.')
        return redirect('order_list')
    
    return render(request, 'orders/order_confirm_delete.html', {'order': order})

@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # Check if user is admin/staff or the order owner
    if not request.user.is_staff and order.customer != request.user:
        messages.error(request, 'You do not have permission to update this order.')
        return redirect('order_list')
    
    if request.method == 'POST':
        form = OrderUpdateForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, f'Order #{order.order_number} status updated to {order.get_status_display()}.')
            
            if request.user.is_staff:
                return redirect('admin:orders_order_changelist')
            else:
                return redirect('order_detail', order_id=order.id)
    else:
        form = OrderUpdateForm(instance=order)
    
    return render(request, 'orders/update_order_status.html', {
        'form': form,
        'order': order
    })