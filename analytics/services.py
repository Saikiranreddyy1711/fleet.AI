from django.db.models import Sum, Count, Avg
from django.utils import timezone
from vehicles.models import Vehicle, VehicleLocation
from trips.models import Trip
from maintenance.models import MaintenanceRecord
from fuel.models import FuelRecord
from decimal import Decimal

class FleetAnalyticsService:
    """
    Centralized service for Fleet KPIs.
    Utilizes Django ORM aggregation to prevent massive Python-side loops.
    """
    
    @staticmethod
    def get_command_center_kpis():
        now = timezone.now()
        
        # Vehicle Stats
        total_vehicles = Vehicle.objects.count()
        available = Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE).count()
        on_trip = Vehicle.objects.filter(status=Vehicle.Status.ON_TRIP).count()
        maintenance = Vehicle.objects.filter(status=Vehicle.Status.MAINTENANCE).count()
        
        # Trip Stats
        active_trips = Trip.objects.filter(status=Trip.Status.IN_PROGRESS).count()
        
        # Financial / Fuel Stats (Simulated today for demo, in production use proper time filtering)
        fuel_stats = FuelRecord.objects.aggregate(
            total_cost=Sum('total_cost'),
            total_liters=Sum('quantity_liters')
        )
        
        maintenance_stats = MaintenanceRecord.objects.aggregate(
            total_cost=Sum('cost')
        )
        
        # Health Score Average
        health_avg = Vehicle.objects.aggregate(avg_health=Avg('fleet_health_score'))['avg_health'] or 100
        
        return {
            'total_vehicles': total_vehicles,
            'available': available,
            'on_trip': on_trip,
            'maintenance': maintenance,
            'active_trips': active_trips,
            'fuel_cost_today': fuel_stats['total_cost'] or Decimal('0.00'),
            'maintenance_cost': maintenance_stats['total_cost'] or Decimal('0.00'),
            'fleet_health_avg': round(health_avg, 1),
            'last_updated': now.strftime("%Y-%m-%d %H:%M:%S")
        }
