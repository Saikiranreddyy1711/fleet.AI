from django.db import transaction
from django.utils import timezone
from vehicles.models import Vehicle
from drivers.models import Driver
from trips.models import Trip
from maintenance.models import MaintenanceRecord
from alerts.models import Alert

class VehicleService:
    @staticmethod
    def get_available_vehicles():
        return Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE)

    @staticmethod
    def get_fleet_health_overview():
        vehicles = Vehicle.objects.all()
        return {
            'total': vehicles.count(),
            'excellent': vehicles.filter(fleet_health_score__gte=90).count(),
            'attention': vehicles.filter(fleet_health_score__lt=90, fleet_health_score__gte=65).count(),
            'critical': vehicles.filter(fleet_health_score__lt=65).count(),
        }

class TripService:
    @staticmethod
    @transaction.atomic
    def start_trip(trip_id, user):
        """
        Implements the robust Start Trip workflow from Part 4 Section 18.
        """
        trip = Trip.objects.select_for_update().get(id=trip_id)
        
        if trip.status != Trip.Status.ASSIGNED and trip.status != Trip.Status.SCHEDULED:
            raise ValueError("Trip must be Scheduled or Assigned to start.")
            
        vehicle = trip.vehicle
        driver = trip.driver
        
        if vehicle.status != Vehicle.Status.AVAILABLE and vehicle.status != Vehicle.Status.ASSIGNED:
            raise ValueError("Vehicle is not available for this trip.")
            
        if driver.status != Driver.Status.AVAILABLE and driver.status != Driver.Status.ASSIGNED:
            raise ValueError("Driver is not available.")
            
        # Update Trip
        trip.status = Trip.Status.IN_TRANSIT
        trip.actual_departure = timezone.now()
        if vehicle.current_odometer:
            trip.starting_odometer = vehicle.current_odometer
        trip.save()
        
        # Update Vehicle
        vehicle.status = Vehicle.Status.ON_TRIP
        vehicle.current_driver = driver
        vehicle.current_route = trip.route
        vehicle.save()
        
        # Update Driver
        driver.status = Driver.Status.DRIVING
        driver.current_vehicle = vehicle
        driver.current_route = trip.route
        driver.save()
        
        return trip

    @staticmethod
    @transaction.atomic
    def complete_trip(trip_id, ending_odometer, fuel_used=None, notes=None):
        """
        Implements the robust Complete Trip workflow from Part 4 Section 19.
        """
        trip = Trip.objects.select_for_update().get(id=trip_id)
        
        if trip.status != Trip.Status.IN_TRANSIT:
            raise ValueError("Trip is not in transit.")
            
        if ending_odometer < (trip.starting_odometer or 0):
            raise ValueError("Ending odometer cannot be less than starting odometer.")
            
        # Update Trip
        trip.status = Trip.Status.COMPLETED
        trip.actual_arrival = timezone.now()
        trip.ending_odometer = ending_odometer
        if trip.starting_odometer:
            trip.distance_covered = ending_odometer - trip.starting_odometer
        if fuel_used:
            trip.fuel_used = fuel_used
        if notes:
            trip.notes = notes
        trip.save()
        
        # Update Vehicle
        vehicle = trip.vehicle
        vehicle.current_odometer = ending_odometer
        vehicle.status = Vehicle.Status.AVAILABLE
        vehicle.save()
        
        # Update Driver
        driver = trip.driver
        driver.status = Driver.Status.AVAILABLE
        driver.completed_trips += 1
        driver.total_trips += 1
        driver.save()
        
        return trip

class AlertService:
    @staticmethod
    def create_alert(title, message, severity=Alert.Level.INFORMATION, vehicle=None, driver=None):
        return Alert.objects.create(
            title=title,
            message=message,
            severity=severity,
            vehicle=vehicle,
            driver=driver
        )
