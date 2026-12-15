import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Incident(models.Model):
    class Type(models.TextChoices):
        ACCIDENT = 'ACCIDENT', _('Accident')
        BREAKDOWN = 'BREAKDOWN', _('Breakdown')
        TRAFFIC_VIOLATION = 'TRAFFIC_VIOLATION', _('Traffic Violation')
        CARGO_DAMAGE = 'CARGO_DAMAGE', _('Cargo Damage')
        ROUTE_ISSUE = 'ROUTE_ISSUE', _('Route Issue')
        VEHICLE_DAMAGE = 'VEHICLE_DAMAGE', _('Vehicle Damage')
        SAFETY_INCIDENT = 'SAFETY_INCIDENT', _('Safety Incident')
        OTHER = 'OTHER', _('Other')
        
    class Severity(models.TextChoices):
        LOW = 'LOW', _('Low')
        MEDIUM = 'MEDIUM', _('Medium')
        HIGH = 'HIGH', _('High')
        CRITICAL = 'CRITICAL', _('Critical')
        
    class Status(models.TextChoices):
        OPEN = 'OPEN', _('Open')
        IN_PROGRESS = 'IN_PROGRESS', _('In Progress')
        RESOLVED = 'RESOLVED', _('Resolved')
        CLOSED = 'CLOSED', _('Closed')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, related_name='incidents')
    driver = models.ForeignKey('drivers.Driver', on_delete=models.SET_NULL, null=True, blank=True, related_name='incidents')
    trip = models.ForeignKey('trips.Trip', on_delete=models.SET_NULL, null=True, blank=True, related_name='incidents')
    
    incident_type = models.CharField(max_length=50, choices=Type.choices, default=Type.OTHER)
    severity = models.CharField(max_length=20, choices=Severity.choices, default=Severity.MEDIUM)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField()
    damage_details = models.TextField(blank=True, null=True)
    injury_indicator = models.BooleanField(default=False)
    
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    police_report_filed = models.BooleanField(default=False)
    
    resolution = models.TextField(blank=True, null=True)
    admin_notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.incident_type} - {self.vehicle} ({self.date})"
