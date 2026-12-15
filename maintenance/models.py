import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class MaintenanceRecord(models.Model):
    class Status(models.TextChoices):
        REPORTED = 'REPORTED', _('Reported')
        SCHEDULED = 'SCHEDULED', _('Scheduled')
        IN_PROGRESS = 'IN_PROGRESS', _('In Progress')
        COMPLETED = 'COMPLETED', _('Completed')
        CANCELLED = 'CANCELLED', _('Cancelled')

    class Priority(models.TextChoices):
        LOW = 'LOW', _('Low')
        MEDIUM = 'MEDIUM', _('Medium')
        HIGH = 'HIGH', _('High')
        CRITICAL = 'CRITICAL', _('Critical')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, related_name='maintenance_records')
    
    maintenance_type = models.CharField(max_length=100)
    problem_description = models.TextField()
    odometer_reading = models.DecimalField(max_digits=10, decimal_places=2)
    
    reported_date = models.DateTimeField(auto_now_add=True)
    scheduled_date = models.DateTimeField(blank=True, null=True)
    service_start = models.DateTimeField(blank=True, null=True)
    service_completion = models.DateTimeField(blank=True, null=True)
    
    service_center = models.CharField(max_length=200, blank=True, null=True)
    mechanic = models.CharField(max_length=100, blank=True, null=True)
    
    priority = models.CharField(max_length=20, choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.REPORTED)
    
    labor_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    parts_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    other_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    
    parts_replaced = models.TextField(blank=True, null=True)
    invoice_document = models.FileField(upload_to='maintenance/invoices/', blank=True, null=True)
    maintenance_report = models.FileField(upload_to='maintenance/reports/', blank=True, null=True)
    
    next_service_date = models.DateField(blank=True, null=True)
    next_service_odometer = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    warranty_applied = models.BooleanField(default=False)
    
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.maintenance_type} for {self.vehicle}"
