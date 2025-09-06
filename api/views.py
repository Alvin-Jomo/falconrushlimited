# api/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from orders.models import Order
from tracking.models import LocationUpdate
from drivers.models import Driver
from .serializers import OrderSerializer, LocationUpdateSerializer, DriverSerializer

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
    
    @action(detail=True, methods=['get'])
    def tracking(self, request, pk=None):
        order = self.get_object()
        location_updates = LocationUpdate.objects.filter(order=order).order_by('-timestamp')
        serializer = LocationUpdateSerializer(location_updates, many=True)
        return Response(serializer.data)

class DriverViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = DriverSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Driver.objects.filter(is_available=True)
    
    @action(detail=True, methods=['post'])
    def update_location(self, request, pk=None):
        driver = self.get_object()
        lat = request.data.get('lat')
        lng = request.data.get('lng')
        
        if lat and lng:
            driver.current_lat = lat
            driver.current_lng = lng
            driver.save()
            return Response({'status': 'location updated'})
        
        return Response({'error': 'Invalid coordinates'}, status=status.HTTP_400_BAD_REQUEST)