from django import forms
from accounts.models import User
from vehicles.models import Vehicle
from trips.models import Trip
from fuel.models import FuelRecord
from maintenance.models import MaintenanceRecord
from expenses.models import Expense
from documents.models import Document

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'role', 'account_status']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'required': True}),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'account_status': forms.Select(attrs={'class': 'form-select'}),
        }

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['registration_number', 'vin', 'manufacturer', 'model', 'manufacturing_year', 'vehicle_type', 'category', 'fuel_type', 'transmission', 'status']
        widgets = {
            'registration_number': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'vin': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'manufacturer': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'model': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'manufacturing_year': forms.NumberInput(attrs={'class': 'form-control', 'required': True}),
            'vehicle_type': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'category': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'fuel_type': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'transmission': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ['vehicle', 'driver', 'start_location', 'destination', 'scheduled_departure', 'expected_arrival', 'status', 'notes']
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'driver': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'start_location': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'destination': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'scheduled_departure': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'expected_arrival': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class FuelRecordForm(forms.ModelForm):
    class Meta:
        model = FuelRecord
        fields = ['vehicle', 'driver', 'date', 'time', 'fuel_type', 'quantity_liters', 'price_per_unit', 'total_cost', 'odometer', 'fuel_station']
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'driver': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'required': True}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time', 'required': True}),
            'fuel_type': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'quantity_liters': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'price_per_unit': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'total_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'odometer': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'required': True}),
            'fuel_station': forms.TextInput(attrs={'class': 'form-control'}),
        }

class MaintenanceRecordForm(forms.ModelForm):
    class Meta:
        model = MaintenanceRecord
        fields = ['vehicle', 'maintenance_type', 'problem_description', 'odometer_reading', 'scheduled_date', 'service_center', 'priority', 'status', 'total_cost']
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'maintenance_type': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'problem_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'required': True}),
            'odometer_reading': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'required': True}),
            'scheduled_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'service_center': forms.TextInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'total_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['category', 'vehicle', 'driver', 'trip', 'amount', 'date', 'vendor', 'description', 'payment_method']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'vehicle': forms.Select(attrs={'class': 'form-select'}),
            'driver': forms.Select(attrs={'class': 'form-select'}),
            'trip': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'required': True}),
            'vendor': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'payment_method': forms.TextInput(attrs={'class': 'form-control'}),
        }

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['category', 'expiry_date', 'vehicle', 'driver', 'file']
