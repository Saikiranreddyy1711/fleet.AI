import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class Document(models.Model):
    class Status(models.TextChoices):
        VALID = 'VALID', _('Valid')
        EXPIRING_SOON = 'EXPIRING_SOON', _('Expiring Soon')
        EXPIRED = 'EXPIRED', _('Expired')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    category = models.CharField(max_length=100)
    
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, null=True, blank=True, related_name='documents')
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, null=True, blank=True, related_name='documents')
    trip = models.ForeignKey('trips.Trip', on_delete=models.SET_NULL, null=True, blank=True, related_name='documents')
    
    file = models.FileField(upload_to='documents/')
    issue_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.VALID)
    uploaded_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.category} Document ({self.id})"
