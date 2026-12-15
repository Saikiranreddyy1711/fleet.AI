from vehicles.models import Vehicle
from maintenance.models import MaintenanceRecord
from fuel.models import FuelRecord
from trips.models import Trip

class ContextService:
    """
    Builds structured, verified context for the LLM to prevent hallucinations.
    (Section 19: Context Engine)
    """
    
    @staticmethod
    def get_vehicle_context(vehicle_id):
        try:
            vehicle = Vehicle.objects.get(id=vehicle_id)
            recent_maintenance = MaintenanceRecord.objects.filter(vehicle=vehicle).order_by('-scheduled_date')[:5]
            recent_fuel = FuelRecord.objects.filter(vehicle=vehicle).order_by('-date')[:5]
            
            context = {
                "id": str(vehicle.id),
                "registration": vehicle.registration_number,
                "status": vehicle.status,
                "current_odometer": vehicle.current_odometer,
                "fleet_health_score": vehicle.fleet_health_score,
                "recent_maintenance": [
                    {"type": m.service_type, "date": str(m.scheduled_date), "status": m.status} 
                    for m in recent_maintenance
                ],
                "recent_fuel_logs": [
                    {"date": str(f.date), "quantity": float(f.quantity_liters), "cost": float(f.total_cost)} 
                    for f in recent_fuel
                ]
            }
            return context
        except Vehicle.DoesNotExist:
            return {"error": "Vehicle not found."}
            
    @staticmethod
    def get_fleet_summary_context():
        total_vehicles = Vehicle.objects.count()
        available = Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE).count()
        maintenance = Vehicle.objects.filter(status=Vehicle.Status.MAINTENANCE).count()
        on_trip = Vehicle.objects.filter(status=Vehicle.Status.ON_TRIP).count()
        
        return {
            "total_fleet_size": total_vehicles,
            "available_vehicles": available,
            "vehicles_in_maintenance": maintenance,
            "vehicles_on_trip": on_trip
        }
