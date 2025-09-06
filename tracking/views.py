# tracking/views.py
from django.shortcuts import render, get_object_or_404, redirect
from orders.models import Order
from .models import LocationUpdate
from core.utils import extract_city_from_address  # Import the helper function

def track_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    location_updates = LocationUpdate.objects.filter(order=order).order_by('-timestamp')
    
    # Extract cities from addresses for mapping
    pickup_city = extract_city_from_address(order.pickup_address)
    delivery_city = extract_city_from_address(order.delivery_address)
    
    # Default coordinates (Nairobi)
    default_coords = {'lat': -1.2921, 'lng': 36.8219, 'status': 'Order received', 'location': 'Nairobi'}
    
    # Get the most recent location update
    current_location_info = default_coords.copy()
    
    if location_updates.exists():
        latest_update = location_updates.first()
        current_location = latest_update.location_description
        
        # Try to geocode the location
        current_coords = geocode_location(current_location, default_coords)
        current_location_info = {
            'lat': current_coords['lat'],
            'lng': current_coords['lng'],
            'status': f"Current location: {current_location}",
            'location': current_location,
            'city': extract_city_from_address(current_location)
        }
    else:
        # Use order status to determine location
        status_to_location = {
            'pending': {'location': pickup_city, 'status': 'Order received at origin'},
            'picked_up': {'location': pickup_city, 'status': 'Picked up from sender'},
            'in_transit': {'location': 'In transit', 'status': 'In transit to destination'},
            'out_for_delivery': {'location': delivery_city, 'status': 'Out for delivery in destination area'},
            'delivered': {'location': delivery_city, 'status': 'Delivered to recipient'},
        }
        
        current_status_info = status_to_location.get(order.status, default_coords)
        current_coords = geocode_location(current_status_info['location'], default_coords)
        current_location_info = {
            'lat': current_coords['lat'],
            'lng': current_coords['lng'],
            'status': current_status_info['status'],
            'location': current_status_info['location'],
            'city': current_status_info['location']
        }
    
    context = {
        'order': order,
        'location_updates': location_updates,
        'current_location': current_location_info,
        'pickup_city': pickup_city,
        'delivery_city': delivery_city,
    }
    
    return render(request, 'tracking/track_order.html', context)
    
def geocode_location(location_name, default_coords):
    """
    Enhanced geocoding function that maps common locations to coordinates
    """
    # Common Kenyan locations with coordinates
    location_coordinates = {
        'nairobi': {'lat': -1.2921, 'lng': 36.8219},
        'mombasa': {'lat': -4.0435, 'lng': 39.6682},
        'kisumu': {'lat': -0.1022, 'lng': 34.7617},
        'nakuru': {'lat': -0.3031, 'lng': 36.0800},
        'eldoret': {'lat': 0.5143, 'lng': 35.2698},
        'thika': {'lat': -1.0333, 'lng': 37.0833},
        'kisii': {'lat': -0.6773, 'lng': 34.7796},
        'nyeri': {'lat': -0.4201, 'lng': 36.9476},
        'machakos': {'lat': -1.5167, 'lng': 37.2667},
        'meru': {'lat': 0.0500, 'lng': 37.6500},
        'lamu': {'lat': -2.2696, 'lng': 40.9006},
        'voi': {'lat': -3.3942, 'lng': 38.5569},
        'garissa': {'lat': -0.4536, 'lng': 39.6401},
        'kakamega': {'lat': 0.2827, 'lng': 34.7519},
        'malindi': {'lat': -3.2175, 'lng': 40.1191},
        'kitale': {'lat': 1.0167, 'lng': 35.0000},
        'nyahururu': {'lat': 0.0381, 'lng': 36.3634},
        'nanyuki': {'lat': 0.0167, 'lng': 37.0667},
        'kericho': {'lat': -0.3670, 'lng': 35.2836},
        'embu': {'lat': -0.5373, 'lng': 37.4574},
        'isiolo': {'lat': 0.3557, 'lng': 37.5833},
        'naivasha': {'lat': -0.7176, 'lng': 36.4311},
        'narok': {'lat': -1.0833, 'lng': 35.8667},
        'migori': {'lat': -1.0667, 'lng': 34.4667},
        'bungoma': {'lat': 0.5667, 'lng': 34.5667},
        'busia': {'lat': 0.4667, 'lng': 34.1167},
        'kitui': {'lat': -1.3667, 'lng': 38.0167},
        'moyale': {'lat': 3.5167, 'lng': 39.0500},
        'lodwar': {'lat': 3.1167, 'lng': 35.6000},
        'kapenguria': {'lat': 1.2333, 'lng': 35.1167},
        'marsabit': {'lat': 2.3333, 'lng': 37.9833},
        'wajir': {'lat': 1.7500, 'lng': 40.0500},
        'mandera': {'lat': 3.9333, 'lng': 41.8667},
        'homa bay': {'lat': -0.5333, 'lng': 34.4500},
        'siaya': {'lat': 0.0667, 'lng': 34.2833},
        'vihiga': {'lat': 0.0833, 'lng': 34.7167},
        'bomet': {'lat': -0.7833, 'lng': 35.3333},
        'kilifi': {'lat': -3.6333, 'lng': 39.8500},
        'kwale': {'lat': -4.1833, 'lng': 39.4500},
        'taita taveta': {'lat': -3.4000, 'lng': 38.3667},
        'tana river': {'lat': -1.5000, 'lng': 40.0000},
        'muranga': {'lat': -0.7167, 'lng': 37.1500},
        'kiambu': {'lat': -1.1667, 'lng': 36.8333},
        'kirinyaga': {'lat': -0.5000, 'lng': 37.2833},
        'nyandarua': {'lat': -0.4167, 'lng': 36.6667},
        'laikipia': {'lat': 0.2500, 'lng': 36.8333},
        'nakuru': {'lat': -0.2833, 'lng': 36.0667},
        'kajiado': {'lat': -1.8500, 'lng': 36.7833},
        'makueni': {'lat': -1.8000, 'lng': 37.6167},
    }
    
    # Common landmarks and areas within cities
    landmark_coordinates = {
        'westlands': {'lat': -1.2633, 'lng': 36.8061},
        'karen': {'lat': -1.3197, 'lng': 36.7086},
        'langata': {'lat': -1.3639, 'lng': 36.7981},
        'industrial area': {'lat': -1.3075, 'lng': 36.8478},
        'upper hill': {'lat': -1.2950, 'lng': 36.8100},
        'kilimani': {'lat': -1.2900, 'lng': 36.7850},
        'lavington': {'lat': -1.2700, 'lng': 36.7800},
        'parklands': {'lat': -1.2600, 'lng': 36.8100},
        'eastleigh': {'lat': -1.2800, 'lng': 36.8500},
        'kibera': {'lat': -1.3100, 'lng': 36.7800},
        'kawangware': {'lat': -1.2900, 'lng': 36.7500},
        'dandora': {'lat': -1.2500, 'lng': 36.8900},
        'embakasi': {'lat': -1.3000, 'lng': 36.9200},
        'ruiru': {'lat': -1.1500, 'lng': 36.9500},
        'juja': {'lat': -1.1000, 'lng': 37.0167},
        'thika road': {'lat': -1.2000, 'lng': 36.9000},
        'mombasa road': {'lat': -1.3500, 'lng': 36.8800},
        'waiyaki way': {'lat': -1.2700, 'lng': 36.8000},
        'airport': {'lat': -1.3192, 'lng': 36.9278},
        'bus station': {'lat': -1.3000, 'lng': 36.8300},
        'train station': {'lat': -1.3000, 'lng': 36.8300},
        'city center': {'lat': -1.2833, 'lng': 36.8167},
        'cbd': {'lat': -1.2833, 'lng': 36.8167},
        'along highway': {'lat': -1.2000, 'lng': 36.9000},
        'main road': {'lat': -1.2000, 'lng': 36.9000},
    }
    
    location_lower = location_name.lower()
    
    # First check if it's a known landmark
    for landmark, coords in landmark_coordinates.items():
        if landmark in location_lower:
            return coords
    
    # Then check if it's a known city
    for city, coords in location_coordinates.items():
        if city in location_lower:
            return coords
    
    # Check for partial matches in city names
    for city, coords in location_coordinates.items():
        if any(word in location_lower for word in city.split()):
            return coords
    
    # Return default coordinates if no match found
    return default_coords

def track_order_form(request):
    if request.method == 'POST':
        order_number = request.POST.get('order_number')
        try:
            order = Order.objects.get(order_number=order_number)
            return redirect('track_order', order_number=order_number)
        except Order.DoesNotExist:
            return render(request, 'tracking/track_form.html', {'error': 'Order not found'})
    
    return render(request, 'tracking/track_form.html')