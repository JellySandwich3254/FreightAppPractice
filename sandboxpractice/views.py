from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Driver, Shipment
from .serialisers import DriverSerializer, ShipmentSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.response import Response

class DriverViewSet(viewsets.ModelViewSet):
    queryset=Driver.objects.all()
    serializer_class= DriverSerializer
    permission_classes=[IsAuthenticated]
    filter_backends=[DjangoFilterBackend]
    filterset_fields=['status']



    @action(detail=True, methods=['get'])
    def shipments(self, request, pk=None):
        driver = self.get_object()
        shipments = Shipment.objects.filter(driver=driver)
        serializer = ShipmentSerializer(shipments, many=True)
        return Response(serializer.data)

class ShipmentViewSet(viewsets.ModelViewSet):
    queryset=Shipment.objects.all()
    serializer_class= ShipmentSerializer
    permission_classes=[IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'driver']


    @action(detail=True, methods=['POST'])
    def assign_driver(self, request, pk=None):
        shipment=self.get_object()
        driver_id=request.data.get('driver_id')
        try:
            driver = Driver.objects.get(id=driver_id)
        except Driver.DoesNotExist:
            return Response({'error': 'Driver not found'}, status=404)
        shipment.driver_id=driver_id
        shipment.save()
        serializer = ShipmentSerializer(shipment)
        return Response(serializer.data)



























'''from django.shortcuts import render
from django.http import HttpResponse
import random

# Create your views here.
def calculate():
    x=1
    y=2
    return x

def say_hello(request):
    x=calculate()
    message = 'Me'
    return render(request, 'hello.html',{'name':message})

def say_bye(request):
    x=random.randint(1,10)
    y=0
    if x > 5:
        return render(request, 'bye.html',{'xvalue':x,'yvalue':y})
    else:
        return render(request, 'bye.html',{'xvalue':x,'yvalue':y})
    '''
