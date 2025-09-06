# drivers/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils import timezone
from django.contrib import messages
from django.db.models import Q
from django.core.exceptions import ObjectDoesNotExist
from functools import wraps

from .models import Driver, Assignment
from orders.models import Order
from tracking.models import LocationUpdate


# ---------------------------
# Custom decorator for drivers
# ---------------------------
def driver_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')  # normal login flow
        if not hasattr(request.user, 'driver'):
            return HttpResponse(
                "<script>alert('You cannot enter this section – access denied!');"
                "window.location.href='/';</script>"
            )
        return view_func(request, *args, **kwargs)
    return _wrapped_view


# ---------------------------
# Views
# ---------------------------
@login_required
@driver_required
def driver_dashboard(request):
    driver = request.user.driver
    assignments = Assignment.objects.filter(driver=driver, completed_at__isnull=True)
    completed_assignments = Assignment.objects.filter(
        driver=driver, completed_at__isnull=False
    ).order_by('-completed_at')[:10]

    # Available orders (pending, not yet assigned)
    available_orders = Order.objects.filter(
        Q(status='pending') & Q(assignment__isnull=True)
    )

    common_locations = [
        "Nairobi CBD", "Mombasa Town", "Kisumu Central", "Nakuru CBD",
        "Eldoret Town", "Thika Town", "Industrial Area", "Westlands",
        "Karen", "Runda", "Airport", "Bus Station", "Main Highway"
    ]

    return render(request, 'drivers/dashboard.html', {
        'driver': driver,
        'assignments': assignments,
        'completed_assignments': completed_assignments,
        'available_orders': available_orders,
        'common_locations': common_locations
    })


@login_required
@driver_required
def update_location(request):
    if request.method == 'POST':
        driver = request.user.driver
        location_description = request.POST.get('location')

        if location_description:
            driver.current_location = location_description
            driver.save()

            active_assignments = Assignment.objects.filter(driver=driver, completed_at__isnull=True)
            for assignment in active_assignments:
                LocationUpdate.objects.create(
                    order=assignment.order,
                    location_description=location_description,
                    notes=f"Driver location update: {location_description}",
                    source='driver'
                )

            messages.success(request, 'Location updated successfully!')
        else:
            messages.error(request, 'Please enter a location description.')

    return redirect('driver_dashboard')


@login_required
@driver_required
def update_order_status(request, order_id):
    if request.method == 'POST':
        order = get_object_or_404(Order, id=order_id)
        new_status = request.POST.get('status')

        if new_status in dict(Order.ORDER_STATUS):
            order.status = new_status
            order.save()

            if new_status == 'delivered':
                try:
                    assignment = Assignment.objects.get(
                        order=order,
                        driver=request.user.driver,
                        completed_at__isnull=True
                    )
                    assignment.completed_at = timezone.now()
                    assignment.save()
                    messages.success(request, f'Order #{order.order_number} marked as delivered!')
                except Assignment.DoesNotExist:
                    messages.error(request, 'Assignment not found.')
            else:
                messages.success(request, f'Order #{order.order_number} status updated.')
        else:
            messages.error(request, 'Invalid status update.')

    return redirect('driver_dashboard')


@login_required
@driver_required
def accept_order(request, order_id):
    if request.method == 'POST':
        driver = request.user.driver
        order = get_object_or_404(Order, id=order_id)

        if Assignment.objects.filter(order=order).exists():
            messages.error(request, f'Order #{order.order_number} is already assigned.')
        else:
            Assignment.objects.create(driver=driver, order=order)
            order.status = 'picked_up'
            order.save()
            messages.success(request, f'You have accepted Order #{order.order_number}!')

    return redirect('driver_dashboard')
