from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from vehicles.models import Vehicle
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds the database with safe, fictional demo data for Fleet presentations.'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Starting demo data generation..."))

        # Create demo admin if no users exist
        if not User.objects.filter(email='admin@fleet.example.com').exists():
            User.objects.create_superuser('admin@fleet.example.com', 'demo_password_123')
            self.stdout.write(self.style.SUCCESS("Created demo admin (admin@fleet.example.com / demo_password_123)"))

        # Create demo vehicles
        manufacturers = ['Volvo', 'Freightliner', 'Kenworth', 'Peterbilt']
        models_list = ['VNL', 'Cascadia', 'T680', 'Model 579']
        
        for i in range(1, 11):
            reg_num = f"FLT-{1000 + i}"
            if not Vehicle.objects.filter(registration_number=reg_num).exists():
                Vehicle.objects.create(
                    registration_number=reg_num,
                    vin=f"1MABCD{random.randint(100000, 999999)}",
                    fleet_number=f"V-{i:03d}",
                    vehicle_type="Heavy Truck",
                    category="Tractor",
                    manufacturer=random.choice(manufacturers),
                    model=random.choice(models_list),
                    manufacturing_year=random.randint(2018, 2024),
                    fuel_type="Diesel",
                    transmission="Automatic",
                    status=random.choice([Vehicle.Status.AVAILABLE, Vehicle.Status.ON_TRIP, Vehicle.Status.MAINTENANCE]),
                    fleet_health_score=random.randint(60, 100)
                )
                self.stdout.write(f"Created vehicle {reg_num}")

        self.stdout.write(self.style.SUCCESS("Successfully seeded demo data!"))
