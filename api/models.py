from django.db import models
from django.utils.crypto import get_random_string

class APIKey(models.Model):
    name = models.CharField(max_length=100)
    key = models.CharField(max_length=64, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.key:
            self.key = 'fai_' + get_random_string(48)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
