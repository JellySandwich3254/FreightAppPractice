from rest_framework import serializers
from .models import Driver
from .models import Shipment

class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = ['id', 'name','phone_number', 'license_number','status','created_at']


class ShipmentSerializer(serializers.ModelSerializer):
    driver = DriverSerializer(read_only=True)
    driver_id=serializers.PrimaryKeyRelatedField(queryset=Driver.objects.all(),source='driver', write_only=True)
    class Meta:
        model= Shipment
        fields = ['id', 'driver','driver_id', 'origin', 'destination', 'cargo_type', 'weight', 'status', 'status','created_at', 'updated_at']