import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Expense(models.Model):
    class Category(models.TextChoices):
        FUEL = 'FUEL', _('Fuel')
        MAINTENANCE = 'MAINTENANCE', _('Maintenance')
        TOLL = 'TOLL', _('Toll')
        INSURANCE = 'INSURANCE', _('Insurance')
        PERMIT = 'PERMIT', _('Permit')
        REPAIR = 'REPAIR', _('Repair')
        DRIVER_EXPENSE = 'DRIVER_EXPENSE', _('Driver Expense')
        TRIP_EXPENSE = 'TRIP_EXPENSE', _('Trip Expense')
        FINE = 'FINE', _('Fine')
        OTHER = 'OTHER', _('Other')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    category = models.CharField(max_length=50, choices=Category.choices, default=Category.OTHER)
    
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, null=True, blank=True, related_name='expenses')
    driver = models.ForeignKey('drivers.Driver', on_delete=models.SET_NULL, null=True, blank=True, related_name='expenses')
    trip = models.ForeignKey('trips.Trip', on_delete=models.SET_NULL, null=True, blank=True, related_name='expenses')
    
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()
    
    vendor = models.CharField(max_length=150, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    
    receipt = models.FileField(upload_to='expenses/receipts/', blank=True, null=True)
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    
    approval_status = models.CharField(max_length=50, default='Pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.category} - {self.amount} ({self.date})"
