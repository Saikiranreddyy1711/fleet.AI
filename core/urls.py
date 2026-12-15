from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard_router, name='dashboard_router'),
    path('fleet/', views.fleet_dashboard, name='fleet_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('driver/', views.driver_dashboard, name='driver_dashboard'),
    path('maintenance/', views.maintenance_dashboard, name='maintenance_dashboard'),
    path('dispatcher/', views.dispatcher_dashboard, name='dispatcher_dashboard'),
    path('fuel/', views.fuel_dashboard, name='fuel_dashboard'),
    path('analytics/', views.analytics_dashboard, name='analytics_dashboard'),
    path('ai-readiness/', views.ai_readiness_center, name='ai_readiness'),
    path('health/', views.system_health, name='system_health'),
    path('integrations/', views.integration_center, name='integrations'),
    
    path('my-fleet/', views.my_fleet_view, name='my_fleet'),
    path('my-fleet/add-vehicle/', views.add_vehicle_view, name='add_vehicle'),
    path('my-fleet/edit-vehicle/<uuid:vehicle_id>/', views.edit_vehicle_view, name='edit_vehicle'),
    path('my-fleet/delete-vehicle/<uuid:vehicle_id>/', views.delete_vehicle_view, name='delete_vehicle'),
    path('my-fleet/add-driver/', views.add_driver_view, name='add_driver'),
    path('my-fleet/delete-driver/<uuid:driver_id>/', views.delete_driver_view, name='delete_driver'),
    path('trips-routes/', views.trips_routes_view, name='trips_routes'),
    path('reports/', views.reports_view, name='reports'),
    path('download-report/', views.download_report, name='download_report'),
    path('ai-assistant/', views.ai_assistant_view, name='ai_assistant'),
    path('alerts/', views.alerts_view, name='alerts'),
    path('maintenance/start/<uuid:wo_id>/', views.maintenance_start, name='maintenance_start'),
    path('maintenance/complete/<uuid:wo_id>/', views.maintenance_complete, name='maintenance_complete'),
    path('maintenance/delete/<uuid:wo_id>/', views.maintenance_delete, name='maintenance_delete'),
    
    path('performance/', views.performance_view, name='performance'),
    path('profile/', views.profile_view, name='profile'),
    path('settings/', views.settings_view, name='settings'),
]
