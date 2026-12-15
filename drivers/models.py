import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _
from accounts.models import User

class Driver(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', _('Available')
        ASSIGNED = 'ASSIGNED', _('Assigned')
        DRIVING = 'DRIVING', _('Driving')
        OFF_DUTY = 'OFF_DUTY', _('Off Duty')
        ON_LEAVE = 'ON_LEAVE', _('On Leave')
        SUSPENDED = 'SUSPENDED', _('Suspended')
        INACTIVE = 'INACTIVE', _('Inactive')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Link to auth User model for login purposes
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driver_profile')
    
    employee_id = models.CharField(max_length=50, unique=True)
    blood_group = models.CharField(max_length=10, blank=True, null=True)
    emergency_contact = models.CharField(max_length=100, blank=True, null=True)
    
    license_number = models.CharField(max_length=50, unique=True)
    license_type = models.CharField(max_length=50)
    license_issue_date = models.DateField()
    license_expiry = models.DateField()
    
    experience_years = models.PositiveIntegerField(default=0)
    joining_date = models.DateField()
    employment_status = models.CharField(max_length=50, default='Active')
    
    # We use string references if needed, but vehicle uses string ref to driver already.
    # We'll rely on the reverse relation from vehicle for 'assigned_vehicle' 
    # or explicitly define it here. Since the prompt asks for 'Assigned Vehicle', 
    # we can define it on the Driver as well, but standard normalization suggests 
    # putting the FK on the Vehicle, or having an Assignment model.
    # As per prompt Section 15: Create an Assignment model.
    # For quick dashboard access, we might keep a cached FK.
    current_vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.SET_NULL, blank=True, null=True, related_name='current_driver_assigned')
    current_route = models.ForeignKey('routes.Route', on_delete=models.SET_NULL, blank=True, null=True, related_name='current_driver_route')
    
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)
    driver_score = models.IntegerField(default=100)
    
    total_trips = models.PositiveIntegerField(default=0)
    completed_trips = models.PositiveIntegerField(default=0)
    incident_count = models.PositiveIntegerField(default=0)
    violations_count = models.PositiveIntegerField(default=0)
    
    certifications = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.employee_id})"
