from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
import json
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from accounts.models import User
from vehicles.models import Vehicle
from drivers.models import Driver
from trips.models import Trip
from fuel.models import FuelRecord
from maintenance.models import MaintenanceRecord
from expenses.models import Expense
from documents.models import Document
from .forms import UserForm, VehicleForm, TripForm

def is_admin(user):
    return user.role in [User.Role.ADMINISTRATOR, User.Role.SUPER_ADMIN]

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def dashboard_view(request):
    # Mock some data if database isn't fully populated yet
    metrics = {
        'total_users': User.objects.count(),
        'total_drivers': Driver.objects.count(),
        'total_vehicles': Vehicle.objects.count(),
        'active_trips': Trip.objects.filter(status='IN_PROGRESS').count(),
        'completed_trips': Trip.objects.filter(status='COMPLETED').count(),
        'avg_health': 85,  # Mocked
        'fuel_consumed': 4520, # Mocked
    }
    
    return render(request, 'admin_portal/dashboard.html', {'metrics': metrics})

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def users_view(request):
    query = request.GET.get('q', '')
    role_filter = request.GET.get('role', '')
    
    users = User.objects.all().order_by('-date_joined')
    
    if query:
        users = users.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query)
        )
    
    if role_filter:
        users = users.filter(role=role_filter)
        
    form = UserForm()
    
    return render(request, 'admin_portal/users.html', {
        'users': users,
        'form': form,
        'search_query': query,
        'role_filter': role_filter,
        'roles': User.Role.choices
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def user_create_view(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Create a placeholder username based on email
            user.username = user.email.split('@')[0]
            # Create a random unusable password, users can reset it
            user.set_unusable_password()
            user.save()
            messages.success(request, f"User {user.email} created successfully.")
        else:
            messages.error(request, "Error creating user. Please check the form data.")
    return redirect('admin_portal:users')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def user_edit_view(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f"User {user.email} updated successfully.")
        else:
            messages.error(request, "Error updating user.")
    return redirect('admin_portal:users')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def fuel_create_view(request):
    from django.utils import timezone
    if request.method == 'POST':
        try:
            vehicle_id = request.POST.get('vehicle_id')
            vehicle = get_object_or_404(Vehicle, id=vehicle_id)
            driver_id = request.POST.get('driver_id')
            driver = Driver.objects.get(id=driver_id) if driver_id else None
            gallons = request.POST.get('gallons')
            cost = request.POST.get('total_cost')
            date = request.POST.get('date') or timezone.now().date()
            location = request.POST.get('location')
            
            FuelRecord.objects.create(
                vehicle=vehicle,
                driver=driver,
                quantity_liters=gallons,
                price_per_unit=float(cost)/float(gallons) if float(gallons) > 0 else 0,
                total_cost=cost,
                fuel_station=location,
                date=date,
                time=timezone.now().time(),
                odometer=vehicle.current_odometer
            )
            messages.success(request, "Fuel log added successfully.")
        except Exception as e:
            messages.error(request, f"Error adding fuel log: {str(e)}")
    return redirect('admin_portal:fuel')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def fuel_edit_view(request, record_id):
    if request.method == 'POST':
        log = get_object_or_404(FuelRecord, id=record_id)
        log.quantity_liters = request.POST.get('gallons', log.quantity_liters)
        log.total_cost = request.POST.get('total_cost', log.total_cost)
        log.fuel_station = request.POST.get('location', log.fuel_station)
        if request.POST.get('date'):
            log.date = request.POST.get('date')
        log.save()
        messages.success(request, "Fuel log updated successfully.")
    return redirect('admin_portal:fuel')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def fuel_delete_view(request, record_id):
    if request.method == 'POST':
        log = get_object_or_404(FuelRecord, id=record_id)
        log.delete()
        messages.success(request, "Fuel log deleted successfully.")
    return redirect('admin_portal:fuel')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def user_delete_view(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(User, id=user_id)
        if user == request.user:
            messages.error(request, "You cannot delete your own account.")
        else:
            user.delete()
            messages.success(request, "User deleted successfully.")
    return redirect('admin_portal:users')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def drivers_view(request):
    drivers = Driver.objects.all().select_related('user', 'current_vehicle')
    return render(request, 'admin_portal/drivers.html', {'drivers': drivers})

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def vehicles_view(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    
    vehicles = Vehicle.objects.all().select_related('current_driver', 'current_driver__user').order_by('-created_at')
    
    if query:
        vehicles = vehicles.filter(
            Q(registration_number__icontains=query) |
            Q(vin__icontains=query) |
            Q(manufacturer__icontains=query) |
            Q(model__icontains=query)
        )
    
    if status_filter:
        vehicles = vehicles.filter(status=status_filter)
        
    form = VehicleForm()
    
    return render(request, 'admin_portal/vehicles.html', {
        'vehicles': vehicles,
        'form': form,
        'search_query': query,
        'status_filter': status_filter,
        'statuses': Vehicle.Status.choices
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def vehicle_create_view(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save()
            messages.success(request, f"Vehicle {vehicle.registration_number} added successfully.")
        else:
            messages.error(request, "Error adding vehicle. Please check the form data.")
    return redirect('admin_portal:vehicles')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def vehicle_edit_view(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            messages.success(request, f"Vehicle {vehicle.registration_number} updated successfully.")
        else:
            messages.error(request, "Error updating vehicle.")
    return redirect('admin_portal:vehicles')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def vehicle_delete_view(request, vehicle_id):
    if request.method == 'POST':
        vehicle = get_object_or_404(Vehicle, id=vehicle_id)
        reg_num = vehicle.registration_number
        vehicle.delete()
        messages.success(request, f"Vehicle {reg_num} deleted.")
    return redirect('admin_portal:vehicles')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def vehicle_detail_view(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    trips = vehicle.trips.all().order_by('-scheduled_departure')[:5]
    maintenance_records = vehicle.maintenance_records.all().order_by('-scheduled_date')[:5]
    fuel_records = vehicle.fuel_records.all().order_by('-date')[:5]
    
    context = {
        'vehicle': vehicle,
        'trips': trips,
        'maintenance_records': maintenance_records,
        'fuel_records': fuel_records
    }
    return render(request, 'admin_portal/vehicle_detail.html', context)

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def trips_view(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    
    trips = Trip.objects.all().select_related('driver__user', 'vehicle', 'route').order_by('-created_at')
    
    if query:
        trips = trips.filter(
            Q(id__icontains=query) |
            Q(start_location__icontains=query) |
            Q(destination__icontains=query) |
            Q(driver__user__first_name__icontains=query) |
            Q(driver__user__last_name__icontains=query)
        )
        
    if status_filter:
        trips = trips.filter(status=status_filter)
        
    form = TripForm()
    
    return render(request, 'admin_portal/trips.html', {
        'trips': trips,
        'form': form,
        'search_query': query,
        'status_filter': status_filter,
        'statuses': Trip.Status.choices
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def trip_create_view(request):
    if request.method == 'POST':
        form = TripForm(request.POST)
        if form.is_valid():
            trip = form.save()
            messages.success(request, f"Trip added successfully.")
        else:
            messages.error(request, "Error adding trip. Please check the form data.")
    return redirect('admin_portal:trips')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def trip_edit_view(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)
    if request.method == 'POST':
        try:
            status = request.POST.get('status')
            if status:
                trip.status = status
                trip.save()
            messages.success(request, f"Trip updated successfully.")
        except Exception as e:
            messages.error(request, f"Error updating trip: {str(e)}")
    return redirect('admin_portal:trips')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def trip_delete_view(request, trip_id):
    if request.method == 'POST':
        trip = get_object_or_404(Trip, id=trip_id)
        trip.delete()
        messages.success(request, "Trip deleted successfully.")
    return redirect('admin_portal:trips')

import csv
from django.http import HttpResponse

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def fuel_export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="fuel_records.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Date', 'Time', 'Vehicle', 'Driver', 'Fuel Type', 'Quantity (L)', 'Price/L', 'Total Cost', 'Odometer'])
    
    records = FuelRecord.objects.all().select_related('vehicle', 'driver', 'driver__user').order_by('-date')
    for record in records:
        driver_name = f"{record.driver.user.first_name} {record.driver.user.last_name}" if record.driver else "Unknown"
        writer.writerow([
            record.date, record.time, record.vehicle.registration_number, driver_name,
            record.fuel_type, record.quantity_liters, record.price_per_unit, record.total_cost, record.odometer
        ])
    return response

from .forms import UserForm, VehicleForm, TripForm, FuelRecordForm, MaintenanceRecordForm, ExpenseForm
from expenses.models import Expense

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def analytics_view(request):
    # Total fuel cost
    total_fuel = FuelRecord.objects.aggregate(total=Sum('total_cost'))['total'] or 0
    # Total maintenance cost
    total_maint = MaintenanceRecord.objects.aggregate(total=Sum('total_cost'))['total'] or 0
    
    # Calculate driver costs (mock calculation for now: $100 per completed trip)
    completed_trips = Trip.objects.filter(status=Trip.Status.COMPLETED).count()
    total_driver_cost = completed_trips * 100
    
    total_costs = float(total_fuel) + float(total_maint) + total_driver_cost
    if total_costs == 0:
        total_costs = 1 # prevent div by zero
        
    cost_data = [
        round((float(total_fuel) / total_costs) * 100),
        round((float(total_maint) / total_costs) * 100),
        round((total_driver_cost / total_costs) * 100)
    ]
    
    # Format total cost for display
    formatted_total_cost = f"${total_costs/1000:.1f}k" if total_costs >= 1000 else f"${total_costs}"

    context = {
        'cost_data': json.dumps(cost_data),
        'total_cost_display': formatted_total_cost,
        'fuel_pct': cost_data[0],
        'maint_pct': cost_data[1],
        'driver_pct': cost_data[2],
    }
    return render(request, 'admin_portal/analytics.html', context)

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def fuel_view(request):
    if request.method == 'POST':
        form = FuelRecordForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fuel record logged successfully!')
            return redirect('admin_portal:fuel')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = FuelRecordForm()
        
    vehicles = Vehicle.objects.all()
    drivers = Driver.objects.all().select_related('user')
    records = FuelRecord.objects.all().select_related('vehicle', 'driver', 'driver__user').order_by('-date')
    return render(request, 'admin_portal/fuel.html', {
        'records': records, 
        'form': form,
        'vehicles': vehicles,
        'drivers': drivers
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def maintenance_view(request):
    if request.method == 'POST':
        form = MaintenanceRecordForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Maintenance record scheduled successfully!')
            return redirect('admin_portal:maintenance')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = MaintenanceRecordForm()
        
    status_filter = request.GET.get('status')
    search_query = request.GET.get('q')
    
    records = MaintenanceRecord.objects.all().select_related('vehicle').order_by('-reported_date')
    
    if status_filter:
        records = records.filter(status=status_filter)
    if search_query:
        from django.db.models import Q
        records = records.filter(
            Q(vehicle__registration_number__icontains=search_query) |
            Q(maintenance_type__icontains=search_query) |
            Q(service_center__icontains=search_query)
        )
        
    statuses = MaintenanceRecord.Status.choices
    vehicles = Vehicle.objects.all()
    return render(request, 'admin_portal/maintenance.html', {
        'records': records, 
        'form': form, 
        'statuses': statuses,
        'status_filter': status_filter,
        'search_query': search_query,
        'vehicles': vehicles
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def maintenance_create_view(request):
    from django.utils import timezone
    if request.method == 'POST':
        try:
            vehicle_id = request.POST.get('vehicle_id')
            vehicle = get_object_or_404(Vehicle, id=vehicle_id)
            service_type = request.POST.get('service_type')
            desc = request.POST.get('description')
            cost = request.POST.get('cost')
            date_str = request.POST.get('scheduled_date')
            
            MaintenanceRecord.objects.create(
                vehicle=vehicle,
                maintenance_type=service_type,
                problem_description=desc,
                total_cost=cost,
                scheduled_date=date_str if date_str else timezone.now(),
                status='SCHEDULED',
                odometer_reading=vehicle.current_odometer
            )
            messages.success(request, "Maintenance record added successfully.")
        except Exception as e:
            messages.error(request, f"Error adding maintenance record: {str(e)}")
    return redirect('admin_portal:maintenance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def maintenance_edit_view(request, record_id):
    if request.method == 'POST':
        record = get_object_or_404(MaintenanceRecord, id=record_id)
        record.maintenance_type = request.POST.get('service_type', record.maintenance_type)
        record.problem_description = request.POST.get('description', record.problem_description)
        record.total_cost = request.POST.get('cost', record.total_cost)
        record.status = request.POST.get('status', record.status)
        if request.POST.get('scheduled_date'):
            record.scheduled_date = request.POST.get('scheduled_date')
        record.save()
        messages.success(request, "Maintenance record updated successfully.")
    return redirect('admin_portal:maintenance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def maintenance_delete_view(request, record_id):
    if request.method == 'POST':
        record = get_object_or_404(MaintenanceRecord, id=record_id)
        record.delete()
        messages.success(request, "Maintenance record deleted successfully.")
    return redirect('admin_portal:maintenance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def assignments_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'unassign':
            vehicle_id = request.POST.get('vehicle_id')
            vehicle = get_object_or_404(Vehicle, id=vehicle_id)
            if vehicle.current_driver:
                driver = vehicle.current_driver
                driver.current_vehicle = None
                driver.save()
                vehicle.current_driver = None
                vehicle.save()
                messages.success(request, f"Driver unassigned from {vehicle.registration_number}.")
        elif action == 'assign':
            vehicle_id = request.POST.get('vehicle_id')
            driver_id = request.POST.get('driver_id')
            vehicle = get_object_or_404(Vehicle, id=vehicle_id)
            driver = get_object_or_404(Driver, id=driver_id)
            
            # Ensure previous associations are cleared
            if driver.current_vehicle:
                old_v = driver.current_vehicle
                old_v.current_driver = None
                old_v.save()
            if vehicle.current_driver:
                old_d = vehicle.current_driver
                old_d.current_vehicle = None
                old_d.save()
                
            vehicle.current_driver = driver
            vehicle.save()
            driver.current_vehicle = vehicle
            driver.save()
            messages.success(request, f"{driver.user.first_name} assigned to {vehicle.registration_number}.")
        
        return redirect('admin_portal:assignments')
        
    vehicles = Vehicle.objects.all().select_related('current_driver', 'current_driver__user')
    drivers = Driver.objects.filter(current_vehicle__isnull=True).select_related('user') # Unassigned drivers
    unassigned_vehicles = Vehicle.objects.filter(current_driver__isnull=True)
    
    return render(request, 'admin_portal/assignments.html', {
        'vehicles': vehicles, 
        'unassigned_drivers': drivers,
        'unassigned_vehicles': unassigned_vehicles
    })

from django.db.models import Sum, Count
import json
from datetime import timedelta

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def analytics_view(request):
    # Total fuel cost
    total_fuel = FuelRecord.objects.aggregate(total=Sum('total_cost'))['total'] or 0
    # Total maintenance cost
    total_maint = MaintenanceRecord.objects.aggregate(total=Sum('total_cost'))['total'] or 0
    
    # Calculate driver costs (mock calculation for now: $100 per completed trip)
    completed_trips = Trip.objects.filter(status=Trip.Status.COMPLETED).count()
    total_driver_cost = completed_trips * 100
    
    total_costs = float(total_fuel) + float(total_maint) + total_driver_cost
    if total_costs == 0:
        total_costs = 1 # prevent div by zero
        
    cost_data = [
        round((float(total_fuel) / total_costs) * 100),
        round((float(total_maint) / total_costs) * 100),
        round((total_driver_cost / total_costs) * 100)
    ]
    
    # Format total cost for display
    formatted_total_cost = f"${total_costs/1000:.1f}k" if total_costs >= 1000 else f"${total_costs}"

    context = {
        'cost_data': json.dumps(cost_data),
        'total_cost_display': formatted_total_cost,
        'fuel_pct': cost_data[0],
        'maint_pct': cost_data[1],
        'driver_pct': cost_data[2],
    }
    return render(request, 'admin_portal/analytics.html', context)

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def analytics_export(request):
    export_format = request.GET.get('format', 'csv')
    
    response = HttpResponse(content_type='text/csv')
    if export_format == 'excel':
        # Send a CSV but with .xls extension so Excel opens it automatically
        response['Content-Disposition'] = 'attachment; filename="fleet_analytics_report.xls"'
    else:
        response['Content-Disposition'] = 'attachment; filename="fleet_analytics_report.csv"'
        
    writer = csv.writer(response)
    writer.writerow(['Report Date', 'Total Vehicles', 'Active Trips', 'Total Fuel Cost', 'Total Maintenance Cost'])
    
    # Just a mock row to simulate the exported data for the demo
    from django.utils import timezone
    writer.writerow([timezone.now().date(), Vehicle.objects.count(), Trip.objects.filter(status=Trip.Status.IN_TRANSIT).count(), '$45,000', '$12,500'])
    
    return response

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expenses_view(request):
    expenses = Expense.objects.all().select_related('vehicle', 'driver', 'driver__user').order_by('-date')
    form = ExpenseForm()
    
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense logged successfully.")
            return redirect('admin_portal:expenses')
        else:
            messages.error(request, f"Error saving expense: {form.errors}")
            
    vehicles = Vehicle.objects.all()
    drivers = Driver.objects.all().select_related('user')
            
    return render(request, 'admin_portal/expenses.html', {
        'expenses': expenses, 
        'form': form,
        'vehicles': vehicles,
        'drivers': drivers
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expense_create_view(request):
    if request.method == 'POST':
        try:
            vehicle_id = request.POST.get('vehicle_id')
            vehicle = get_object_or_404(Vehicle, id=vehicle_id) if vehicle_id else None
            driver_id = request.POST.get('driver_id')
            driver = Driver.objects.get(id=driver_id) if driver_id else None
            
            Expense.objects.create(
                vehicle=vehicle,
                driver=driver,
                expense_type=request.POST.get('expense_type'),
                amount=request.POST.get('amount'),
                date=request.POST.get('date'),
                description=request.POST.get('description'),
                status='PENDING'
            )
            messages.success(request, 'Expense created successfully.')
        except Exception as e:
            messages.error(request, f'Error creating expense: {str(e)}')
    return redirect('admin_portal:expenses')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expense_edit_view(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated successfully.")
            return redirect('admin_portal:expenses')
    return redirect('admin_portal:expenses')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expense_delete_view(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, "Expense deleted successfully.")
    return redirect('admin_portal:expenses')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expense_approve(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)
    if request.method == 'POST':
        expense.approval_status = 'Approved'
        expense.save()
        messages.success(request, "Expense approved.")
    return redirect('admin_portal:expenses')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def expense_export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="fleet_expenses.csv"'
    writer = csv.writer(response)
    writer.writerow(['Date', 'Category', 'Vendor', 'Amount', 'Status', 'Vehicle', 'Driver'])
    
    for e in Expense.objects.all().order_by('-date'):
        vehicle_reg = e.vehicle.registration_number if e.vehicle else ''
        driver_name = f"{e.driver.user.first_name} {e.driver.user.last_name}" if e.driver else ''
        writer.writerow([e.date, e.get_category_display(), e.vendor, e.amount, e.approval_status, vehicle_reg, driver_name])
        
    return response

from documents.models import Document
from .forms import DocumentForm

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def compliance_view(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.uploaded_by = request.user
            doc.save()
            messages.success(request, "Document uploaded successfully.")
            return redirect('admin_portal:compliance')
        else:
            messages.error(request, f"Upload failed: {form.errors}")

    documents = Document.objects.all().order_by('expiry_date')
    vehicles = Vehicle.objects.all()
    drivers = Driver.objects.all().select_related('user')
    return render(request, 'admin_portal/compliance.html', {
        'documents': documents,
        'vehicles': vehicles,
        'drivers': drivers
    })

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def document_create_view(request):
    if request.method == 'POST':
        try:
            vehicle_id = request.POST.get('vehicle')
            driver_id = request.POST.get('driver')
            category = request.POST.get('category')
            expiry_date = request.POST.get('expiry_date')
            file = request.FILES.get('file')
            
            vehicle = get_object_or_404(Vehicle, id=vehicle_id) if vehicle_id else None
            
            # The HTML template loops over "drivers" which is `Driver.objects.all().select_related('user')`
            # and uses `d.id`. So driver_id matches `Driver` model.
            driver = None
            if driver_id:
                driver = get_object_or_404(Driver, id=driver_id)
            
            from documents.models import Document
            doc = Document(
                category=category,
                vehicle=vehicle,
                driver=driver,
                uploaded_by=request.user
            )
            if expiry_date:
                doc.expiry_date = expiry_date
            if file:
                doc.file = file
            doc.save()
            messages.success(request, 'Document uploaded successfully.')
        except Exception as e:
            messages.error(request, f'Error adding document: {str(e)}')
    return redirect('admin_portal:compliance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def document_edit_view(request, doc_id):
    if request.method == 'POST':
        try:
            from documents.models import Document
            doc = get_object_or_404(Document, id=doc_id)
            
            doc.category = request.POST.get('category', doc.category)
            
            if request.POST.get('expiry_date'):
                doc.expiry_date = request.POST.get('expiry_date')
            
            if request.FILES.get('file'):
                doc.file = request.FILES.get('file')
                
            doc.save()
            messages.success(request, 'Document edited successfully.')
        except Exception as e:
            messages.error(request, f'Error editing document: {str(e)}')
    return redirect('admin_portal:compliance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def document_delete_view(request, doc_id):
    if request.method == 'POST':
        doc = get_object_or_404(Document, id=doc_id)
        # the FileField will automatically clean up the file if django-cleanup is installed,
        # but otherwise it stays on disk, which is fine for mockups.
        doc.delete()
        messages.success(request, "Document deleted successfully.")
    return redirect('admin_portal:compliance')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def ai_intelligence_view(request):
    return render(request, 'admin_portal/ai_intelligence.html')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def ai_forecasting_view(request):
    return render(request, 'admin_portal/ai_forecasting.html')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def alerts_view(request):
    return render(request, 'admin_portal/alerts.html')

from core.models import CompanySettings
from api.models import APIKey

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def settings_view(request):
    settings_obj = CompanySettings.load()
    api_keys = APIKey.objects.all().order_by('-created_at')
    
    if request.method == 'POST':
        settings_obj.company_name = request.POST.get('company_name', settings_obj.company_name)
        settings_obj.primary_email = request.POST.get('primary_email', settings_obj.primary_email)
        settings_obj.timezone = request.POST.get('timezone', settings_obj.timezone)
        settings_obj.currency = request.POST.get('currency', settings_obj.currency)
        
        settings_obj.ai_auto_dispatch = request.POST.get('ai_auto_dispatch') == 'on'
        settings_obj.ai_predictive_maint = request.POST.get('ai_predictive_maint') == 'on'
        
        settings_obj.enforce_2fa = request.POST.get('enforce_2fa') == 'on'
        
        session_timeout = request.POST.get('session_timeout')
        if session_timeout and session_timeout.isdigit():
            settings_obj.session_timeout = int(session_timeout)
            
        settings_obj.notification_email = request.POST.get('notification_email', settings_obj.notification_email)
        settings_obj.webhook_url = request.POST.get('webhook_url', settings_obj.webhook_url)
        
        settings_obj.save()
        messages.success(request, "Global settings updated successfully.")
        return redirect('admin_portal:settings')
        
    return render(request, 'admin_portal/settings.html', {'settings': settings_obj, 'api_keys': api_keys})

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def generate_api_key_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', 'Default Key')
        APIKey.objects.create(name=name)
        messages.success(request, "API Key generated successfully.")
    return redirect('admin_portal:settings')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def delete_api_key_view(request, key_id):
    if request.method == 'POST':
        key = get_object_or_404(APIKey, id=key_id)
        key.delete()
        messages.success(request, "API Key deleted successfully.")
    return redirect('admin_portal:settings')

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def smart_dispatch_resources(request):
    vehicles = Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE, fleet_health_score__gte=50)
    vehicle_data = [{
        'id': str(v.id),
        'registration_number': v.registration_number,
        'model': f"{v.manufacturer} {v.model}",
        'health': v.fleet_health_score,
        'type': v.vehicle_type
    } for v in vehicles]
    
    drivers = Driver.objects.filter(status=Driver.Status.AVAILABLE, user__is_active=True)
    driver_data = [{
        'id': str(d.id),
        'name': f"{d.user.first_name} {d.user.last_name}",
        'license_type': d.license_type,
        'experience': d.experience_years,
        'score': d.driver_score
    } for d in drivers]
    
    return JsonResponse({'vehicles': vehicle_data, 'drivers': driver_data})

@login_required
@user_passes_test(is_admin, login_url='/accounts/admin-login/')
def create_trip_dispatch(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            vehicle = get_object_or_404(Vehicle, id=data.get('vehicle_id'))
            driver = get_object_or_404(Driver, id=data.get('driver_id'))
            
            trip = Trip.objects.create(
                vehicle=vehicle,
                driver=driver,
                start_location=data.get('start_location'),
                destination=data.get('destination'),
                cargo_type=data.get('cargo_type'),
                cargo_weight=data.get('cargo_weight') or 0,
                status=Trip.Status.SCHEDULED,
            )
            
            vehicle.status = Vehicle.Status.ASSIGNED
            vehicle.save()
            driver.status = Driver.Status.ASSIGNED
            driver.save()
            
            messages.success(request, f"Trip successfully dispatched!")
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)
