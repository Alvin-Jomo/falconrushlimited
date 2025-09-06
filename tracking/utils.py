# tracking/utils.py
import googlemaps
from django.conf import settings

def get_google_maps_client():
    return googlemaps.Client(key=settings.GOOGLE_MAPS_API_KEY)

def get_route_polyline(origin, destination):
    gmaps = get_google_maps_client()
    
    try:
        directions_result = gmaps.directions(origin, destination, mode="driving")
        
        if directions_result:
            overview_polyline = directions_result[0]['overview_polyline']['points']
            distance = directions_result[0]['legs'][0]['distance']['text']
            duration = directions_result[0]['legs'][0]['duration']['text']
            
            return {
                'polyline': overview_polyline,
                'distance': distance,
                'duration': duration
            }
    except Exception as e:
        print(f"Error getting directions: {e}")
    
    return None

def geocode_address(address):
    gmaps = get_google_maps_client()
    
    try:
        geocode_result = gmaps.geocode(address)
        if geocode_result:
            location = geocode_result[0]['geometry']['location']
            return location
    except Exception as e:
        print(f"Error geocoding address: {e}")
    
    return None