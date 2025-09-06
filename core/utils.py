# core/utils.py
import re
from django.utils.html import format_html

def extract_city_from_address(address):
    """
    Try to extract city name from an address string
    """
    # Common Kenyan cities and towns
    kenyan_cities = [
        'nairobi', 'mombasa', 'kisumu', 'nakuru', 'eldoret', 'thika',
        'malindi', 'kitale', 'garissa', 'kakamega', 'kisii', 'nyeri',
        'machakos', 'meru', 'lamu', 'voi', 'wajir', 'mandera', 'lodwar'
    ]
    
    address_lower = address.lower()
    
    # Look for city names in the address
    for city in kenyan_cities:
        if city in address_lower:
            return city.capitalize()
    
    # If no city found, try to extract the last part (usually the city)
    parts = address.split(',')
    if len(parts) > 1:
        # The last part is often the city
        possible_city = parts[-1].strip()
        if possible_city and len(possible_city) > 2:  # Avoid very short strings
            return possible_city
    
    # If all else fails, return the first few words
    return ' '.join(address.split()[:3])