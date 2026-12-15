from django.core.management.base import BaseCommand
import random
from datetime import timedelta
from django.utils import timezone
from accounts.models import User
from drivers.models import Driver
from vehicles.models import Vehicle
from routes.models import Route
from trips.models import Trip
from maintenance.models import MaintenanceRecord
from fuel.models import FuelRecord
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Seeds the database with mock fleet data'

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding database...")
        
        self.stdout.write("Creating Vehicles...")
        manufacturers = ['Ford', 'Volvo', 'Peterbilt', 'Freightliner', 'Kenworth']
        models = ['F-150', 'VNL', 'Model 389', 'Cascadia', 'T680']
        
        vehicles = []
        for i in range(15):
            v, _ = Vehicle.objects.get_or_create(
                registration_number=f"TRK-{1000+i}",
                defaults={
                    'vin': f"1HGCM82633A00{i}",
                    'manufacturer': random.choice(manufacturers),
                    'model': random.choice(models),
                    'manufacturing_year': random.randint(2018, 2024),
                    'vehicle_type': 'Truck',
                    'category': 'Heavy Duty',
                    'fuel_type': 'Diesel',
                    'transmission': 'Automatic',
                    'status': random.choice(['Available', 'Available', 'Available', 'On Trip', 'Maintenance']),
                    'current_odometer': random.randint(10000, 150000),
                    'fleet_health_score': random.randint(65, 100),
                }
            )
            vehicles.append(v)
            
        self.stdout.write("Creating Drivers...")
        drivers = []
        for i in range(10):
            email = f"driver{i}@fleet.com"
            user, _ = User.objects.get_or_create(
                email=email,
                defaults={
                    'username': email,
                    'first_name': f"Driver",
                    'last_name': f"{i}",
                    'password': make_password('Fleet123!'),
                    'role': User.Role.DRIVER
                }
            )
            d, _ = Driver.objects.get_or_create(
                user=user,
                defaults={
                    'employee_id': f"DRV-{100+i}",
                    'license_number': f"LIC{i}98234",
                    'license_type': 'CDL-A',
                    'license_issue_date': '2020-01-01',
                    'license_expiry': '2028-01-01',
                    'joining_date': '2022-01-01',
                    'status': 'Available'
                }
            )
            drivers.append(d)
            
        self.stdout.write("Creating Routes...")
        routes = []
        cities = ['New York, NY', 'Boston, MA', 'Philadelphia, PA', 'Washington, DC', 'Baltimore, MD', 'Chicago, IL', 'Detroit, MI', 'Cleveland, OH']
        for i in range(10):
            start = random.choice(cities)
            end = random.choice([c for c in cities if c != start])
            dist = random.randint(50, 500)
            r, _ = Route.objects.get_or_create(
                name=f"{start} to {end}",
                defaults={
                    'source': start,
                    'destination': end,
                    'distance_km': dist,
                    'estimated_duration_mins': int(dist / 60 * 60),
                    'risk_level': random.choice(['LOW', 'MEDIUM', 'HIGH']),
                    'is_active': True
                }
            )
            routes.append(r)
            
        self.stdout.write("Creating Trips, Maintenance, and Fuel Logs...")
        now = timezone.now()
        
        for v in vehicles:
            # Create 3-5 past trips
            for _ in range(random.randint(3, 5)):
                Trip.objects.create(
                    vehicle=v,
                    driver=random.choice(drivers),
                    route=random.choice(routes),
                    status='COMPLETED',
                    scheduled_departure=now - timedelta(days=random.randint(2, 30)),
                    expected_arrival=now - timedelta(days=random.randint(1, 29)),
                    cargo_weight=random.randint(5000, 40000)
                )
                
            # Create 1 upcoming trip
            Trip.objects.create(
                vehicle=v,
                driver=random.choice(drivers),
                route=random.choice(routes),
                status='SCHEDULED',
                scheduled_departure=now + timedelta(days=random.randint(1, 5)),
                expected_arrival=now + timedelta(days=random.randint(2, 6)),
                cargo_weight=random.randint(5000, 40000)
            )
            
            # Create 2 maintenance records
            MaintenanceRecord.objects.create(
                vehicle=v,
                maintenance_type='Oil Change',
                problem_description='Routine oil and filter change',
                odometer_reading=random.randint(10000, 150000),
                scheduled_date=now - timedelta(days=random.randint(10, 60)),
                service_completion=now - timedelta(days=random.randint(10, 60)),
                total_cost=random.randint(150, 300),
                status='COMPLETED'
            )
            MaintenanceRecord.objects.create(
                vehicle=v,
                maintenance_type='Brake Inspection',
                problem_description='Check brake pads and rotors',
                odometer_reading=random.randint(10000, 150000),
                scheduled_date=now + timedelta(days=random.randint(5, 30)),
                total_cost=random.randint(100, 500),
                status='SCHEDULED'
            )
            
            # Create 3 fuel records
            for _ in range(3):
                liters = round(random.uniform(50.0, 300.0), 2)
                FuelRecord.objects.create(
                    vehicle=v,
                    driver=random.choice(drivers),
                    fuel_type='Diesel',
                    quantity_liters=liters,
                    price_per_unit=round(random.uniform(1.20, 1.80), 2),
                    total_cost=round(liters * 1.50, 2),
                    fuel_station=random.choice(cities),
                    odometer=random.randint(10000, 150000),
                    date=now.date() - timedelta(days=random.randint(1, 30)),
                    time=now.time()
                )
                
        self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))
