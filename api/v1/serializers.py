from rest_framework import serializers
from vehicles.models import Vehicle, VehicleLocation

class VehicleLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehicleLocation
        fields = ['latitude', 'longitude', 'speed', 'heading', 'recorded_at', 'source']

class VehicleSerializer(serializers.ModelSerializer):
    current_location = serializers.SerializerMethodField()
    
    class Meta:
        model = Vehicle
        fields = [
            'id', 'registration_number', 'vin', 'fleet_number', 
            'vehicle_type', 'manufacturer', 'model', 'status',
            'fleet_health_score', 'current_location'
        ]
        
    def get_current_location(self, obj):
        # Fetch the most recent location
        loc = obj.location_history.order_by('-recorded_at').first()
        if loc:
            return VehicleLocationSerializer(loc).data
        return None
