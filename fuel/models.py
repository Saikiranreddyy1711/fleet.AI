import uuid
from django.db import models

class FuelRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, related_name='fuel_records')
    driver = models.ForeignKey('drivers.Driver', on_delete=models.SET_NULL, null=True, blank=True, related_name='fuel_records')
    trip = models.ForeignKey('trips.Trip', on_delete=models.SET_NULL, null=True, blank=True, related_name='fuel_records')
    
    date = models.DateField()
    time = models.TimeField()
    
    fuel_type = models.CharField(max_length=50)
    quantity_liters = models.DecimalField(max_digits=8, decimal_places=2)
    price_per_unit = models.DecimalField(max_digits=8, decimal_places=2)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    
    fuel_station = models.CharField(max_length=150, blank=True, null=True)
    
    odometer = models.DecimalField(max_digits=10, decimal_places=2)
    previous_odometer = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    distance_since_last_fill = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    calculated_mileage = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    
    payment_type = models.CharField(max_length=50, blank=True, null=True)
    receipt = models.FileField(upload_to='fuel_receipts/', blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.pk:
            # New record: find previous record for this vehicle
            last_record = FuelRecord.objects.filter(vehicle=self.vehicle).order_by('-odometer').first()
            if last_record and self.odometer > last_record.odometer:
                self.previous_odometer = last_record.odometer
                self.distance_since_last_fill = self.odometer - last_record.odometer
                
                if self.quantity_liters and self.quantity_liters > 0:
                    # Efficiency: km/L
                    self.calculated_mileage = self.distance_since_last_fill / self.quantity_liters
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Fuel Record {self.id} for {self.vehicle}"
