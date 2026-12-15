import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Route(models.Model):
    class RiskLevel(models.TextChoices):
        LOW = 'LOW', _('Low')
        MEDIUM = 'MEDIUM', _('Medium')
        HIGH = 'HIGH', _('High')
        CRITICAL = 'CRITICAL', _('Critical')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    source = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    waypoints = models.JSONField(blank=True, null=True, help_text="List of waypoints/stops")
    
    distance_km = models.DecimalField(max_digits=8, decimal_places=2)
    estimated_duration_mins = models.PositiveIntegerField()
    
    route_type = models.CharField(max_length=50, blank=True, null=True)
    traffic_level = models.CharField(max_length=50, blank=True, null=True)
    road_condition = models.CharField(max_length=50, blank=True, null=True)
    toll_cost_estimate = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)
    expected_fuel_liters = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    
    risk_level = models.CharField(max_length=20, choices=RiskLevel.choices, default=RiskLevel.LOW)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.source} to {self.destination})"
