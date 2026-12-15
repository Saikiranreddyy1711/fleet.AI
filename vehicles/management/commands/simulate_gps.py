from django.core.management.base import BaseCommand
from vehicles.models import Vehicle, VehicleLocation
from django.utils import timezone
import random
import datetime

class Command(BaseCommand):
    help = 'Simulates GPS locations for available vehicles (development only)'

    def handle(self, *args, **kwargs):
        vehicles = Vehicle.objects.all()
        
        if not vehicles.exists():
            self.stdout.write(self.style.WARNING("No vehicles found. Cannot simulate GPS."))
            return
            
        # Base coordinates (e.g., center of a generic city or the depot)
        base_lat = 34.0522 # LA
        base_lon = -118.2437
        
        locations_created = 0
        now = timezone.now()
        
        for vehicle in vehicles:
            # Generate 5-10 historical points per vehicle
            num_points = random.randint(5, 10)
            for i in range(num_points):
                lat = base_lat + random.uniform(-0.1, 0.1)
                lon = base_lon + random.uniform(-0.1, 0.1)
                
                VehicleLocation.objects.create(
                    vehicle=vehicle,
                    latitude=lat,
                    longitude=lon,
                    speed=random.uniform(0, 80),
                    heading=random.uniform(0, 360),
                    recorded_at=now - datetime.timedelta(minutes=i*15),
                    source='DEV_SIMULATION'
                )
                locations_created += 1
                
        self.stdout.write(self.style.SUCCESS(f"Successfully simulated {locations_created} GPS records for {vehicles.count()} vehicles."))
