from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('features/', views.features, name='features'),
    path('solutions/', views.solutions, name='solutions'),
    path('ai-technology/', views.ai_technology, name='ai_technology'),
    path('architecture/', views.architecture, name='architecture'),

    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('privacy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
]
