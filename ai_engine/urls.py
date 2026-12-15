from django.urls import path
from . import views

app_name = 'ai_engine'

urlpatterns = [
    path('', views.ai_dashboard, name='dashboard'),
    path('assistant/', views.ai_assistant, name='assistant'),
    path('api/chat/', views.api_chat, name='api_chat'),
    path('api/tts/', views.api_tts, name='api_tts'),
]
