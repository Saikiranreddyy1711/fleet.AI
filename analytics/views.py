from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .services import FleetAnalyticsService
from vehicles.models import VehicleLocation
import json

@login_required
def command_center(request):
    """
    Part 6: Fleet Command Center
    The ultimate operational dashboard combining GPS, Analytics, and AI.
    """
    kpis = FleetAnalyticsService.get_command_center_kpis()
    
    latest_locations = []
    vehicles_with_location = set()
    for loc in VehicleLocation.objects.order_by('-recorded_at'):
        if loc.vehicle_id not in vehicles_with_location:
            vehicles_with_location.add(loc.vehicle_id)
            latest_locations.append({
                'id': str(loc.id),
                'vehicle_id': str(loc.vehicle_id),
                'reg': loc.vehicle.registration_number,
                'status': loc.vehicle.status,
                'lat': float(loc.latitude),
                'lon': float(loc.longitude),
                'recorded_at': loc.recorded_at.isoformat(),
                'source': loc.source
            })
            if len(latest_locations) >= 100:
                break

    context = {
        'kpis': kpis,
        'locations_json': json.dumps(latest_locations),
    }
    return render(request, 'analytics/command_center.html', context)


@login_required
def global_analytics(request):
    """
    Part 6: Global Analytics Center
    Provides drill-down charts for Fuel, Maintenance, and Trips.
    Includes 'Ask AI' integration hooks for Part 5.
    """
    context = {
        'fuel_trend': [1200, 1150, 1400, 1300, 1800, 1750, 1600],
        'maintenance_costs': [450, 200, 800, 150, 300, 900, 400],
        'labels': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    }
    return render(request, 'analytics/global_analytics.html', context)
