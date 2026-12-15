from django.urls import path
from . import views

app_name = 'api_v1'

urlpatterns = [
    path('vehicles/', views.VehicleListAPIView.as_view(), name='vehicle_list'),
]
