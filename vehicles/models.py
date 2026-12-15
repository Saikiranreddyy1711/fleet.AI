import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Vehicle(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', _('Available')
        ASSIGNED = 'ASSIGNED', _('Assigned')
        ON_TRIP = 'ON_TRIP', _('On Trip')
        IDLE = 'IDLE', _('Idle')
        MAINTENANCE = 'MAINTENANCE', _('Maintenance')
        BREAKDOWN = 'BREAKDOWN', _('Breakdown')
        OUT_OF_SERVICE = 'OUT_OF_SERVICE', _('Out of Service')
        RETIRED = 'RETIRED', _('Retired')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    registration_number = models.CharField(max_length=50, unique=True)
    vin = models.CharField(max_length=50, unique=True, verbose_name="VIN")
    fleet_number = models.CharField(max_length=50, blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    vehicle_type = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    manufacturer = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    manufacturing_year = models.PositiveIntegerField()
    engine_number = models.CharField(max_length=50, blank=True, null=True)
    chassis_number = models.CharField(max_length=50, blank=True, null=True)
    fuel_type = models.CharField(max_length=50)
    transmission = models.CharField(max_length=50)
    engine_capacity = models.CharField(max_length=50, blank=True, null=True)
    fuel_tank_capacity = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    current_odometer = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    
    purchase_date = models.DateField(blank=True, null=True)
    purchase_cost = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    current_value = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    ownership_type = models.CharField(max_length=50, blank=True, null=True)
    
    registration_date = models.DateField(blank=True, null=True)
    registration_expiry = models.DateField(blank=True, null=True)
    insurance_provider = models.CharField(max_length=100, blank=True, null=True)
    insurance_policy_number = models.CharField(max_length=100, blank=True, null=True)
    insurance_expiry = models.DateField(blank=True, null=True)
    fitness_certificate_expiry = models.DateField(blank=True, null=True)
    pollution_certificate_expiry = models.DateField(blank=True, null=True)
    
    # Relationships via string references to avoid circular imports during scaffolding
    current_driver = models.ForeignKey('drivers.Driver', on_delete=models.SET_NULL, blank=True, null=True, related_name='assigned_vehicles')
    current_route = models.ForeignKey('routes.Route', on_delete=models.SET_NULL, blank=True, null=True, related_name='active_vehicles')
    
    current_location = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)
    fleet_health_score = models.IntegerField(default=100)
    last_service_date = models.DateField(blank=True, null=True)
    next_service_date = models.DateField(blank=True, null=True)
    
    vehicle_image = models.ImageField(upload_to='vehicles/', blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.registration_number} - {self.manufacturer} {self.model}"

class VehicleLocation(models.Model):
    """
    Historical GPS location tracking for vehicles.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='location_history')
    trip = models.ForeignKey('trips.Trip', on_delete=models.SET_NULL, null=True, blank=True)
    
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    speed = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True) # km/h
    heading = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True) # degrees
    
    recorded_at = models.DateTimeField()
    received_at = models.DateTimeField(auto_now_add=True)
    
    source = models.CharField(max_length=50, default='GPS_DEVICE') # GPS_DEVICE, MOBILE_APP, DEV_SIMULATION
    
    class Meta:
        indexes = [
            models.Index(fields=['vehicle', '-recorded_at']),
            models.Index(fields=['trip']),
        ]
        
    def __str__(self):
        return f"{self.vehicle.registration_number} at {self.recorded_at}"

class Geofence(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50) # WAREHOUSE, DEPOT, RESTRICTED
    
    # Simple circular geofence for MVP
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    radius_meters = models.IntegerField(default=500)
    
    status = models.CharField(max_length=20, default='ACTIVE')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
