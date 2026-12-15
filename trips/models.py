import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Trip(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = 'SCHEDULED', _('Scheduled')
        ASSIGNED = 'ASSIGNED', _('Assigned')
        STARTED = 'STARTED', _('Started')
        IN_TRANSIT = 'IN_TRANSIT', _('In Transit')
        DELAYED = 'DELAYED', _('Delayed')
        COMPLETED = 'COMPLETED', _('Completed')
        CANCELLED = 'CANCELLED', _('Cancelled')
        FAILED = 'FAILED', _('Failed')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, related_name='trips')
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='trips')
    route = models.ForeignKey('routes.Route', on_delete=models.SET_NULL, null=True, blank=True, related_name='trips')
    
    start_location = models.CharField(max_length=200, blank=True, null=True)
    destination = models.CharField(max_length=200, blank=True, null=True)
    
    scheduled_departure = models.DateTimeField(blank=True, null=True)
    actual_departure = models.DateTimeField(blank=True, null=True)
    expected_arrival = models.DateTimeField(blank=True, null=True)
    actual_arrival = models.DateTimeField(blank=True, null=True)
    
    starting_odometer = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    ending_odometer = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    distance_covered = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    fuel_used = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    
    cargo_type = models.CharField(max_length=100, blank=True, null=True)
    cargo_weight = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    trip_purpose = models.CharField(max_length=100, blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SCHEDULED)
    
    delay_duration_mins = models.PositiveIntegerField(default=0)
    delay_reason = models.TextField(blank=True, null=True)
    route_deviation = models.BooleanField(default=False)
    incident_occurred = models.BooleanField(default=False)
    
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Trip {self.id} - {self.vehicle}"
