import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Alert(models.Model):
    class Level(models.TextChoices):
        INFORMATION = 'INFORMATION', _('Information')
        LOW = 'LOW', _('Low')
        MEDIUM = 'MEDIUM', _('Medium')
        HIGH = 'HIGH', _('High')
        CRITICAL = 'CRITICAL', _('Critical')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    severity = models.CharField(max_length=20, choices=Level.choices, default=Level.INFORMATION)
    title = models.CharField(max_length=200)
    message = models.TextField()
    
    # Generic relation or explicit relations for alerts
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, null=True, blank=True)
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, null=True, blank=True)
    
    is_read = models.BooleanField(default=False)
    is_resolved = models.BooleanField(default=False)
    
    resolved_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.severity}] {self.title}"
