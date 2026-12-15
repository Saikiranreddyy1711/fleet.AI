from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('command-center/', views.command_center, name='command_center'),
    path('global/', views.global_analytics, name='global_analytics'),
]
