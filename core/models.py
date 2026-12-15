from django.db import models

class CompanySettings(models.Model):
    company_name = models.CharField(max_length=255, default='Fleet AI Corp')
    primary_email = models.EmailField(default='admin@fleetai.com')
    timezone = models.CharField(max_length=50, default='EST (Eastern Standard Time)')
    currency = models.CharField(max_length=20, default='USD ($)')
    
    ai_auto_dispatch = models.BooleanField(default=True)
    ai_predictive_maint = models.BooleanField(default=True)

    enforce_2fa = models.BooleanField(default=False)
    session_timeout = models.IntegerField(default=30)
    
    notification_email = models.EmailField(blank=True, null=True)
    webhook_url = models.URLField(blank=True, null=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super(CompanySettings, self).save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return "Global Settings"
