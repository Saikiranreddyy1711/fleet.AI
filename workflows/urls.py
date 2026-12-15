from django.urls import path
from . import views

app_name = 'workflows'

urlpatterns = [
    path('my-tasks/', views.my_tasks, name='my_tasks'),
]
