import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class AIModelRegistry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    version = models.CharField(max_length=50)
    ai_module = models.CharField(max_length=100) # e.g., 'predictive_maintenance', 'llm_generation'
    status = models.CharField(max_length=50, default='ACTIVE')
    metrics = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} v{self.version} ({self.ai_module})"

class AIConversation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='ai_conversations')
    title = models.CharField(max_length=255)
    module = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class AIMessage(models.Model):
    class Role(models.TextChoices):
        USER = 'USER', _('User')
        SYSTEM = 'SYSTEM', _('System')
        ASSISTANT = 'ASSISTANT', _('Assistant')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    conversation = models.ForeignKey(AIConversation, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=20, choices=Role.choices)
    content = models.TextField()
    evidence_metadata = models.JSONField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    model_used = models.ForeignKey(AIModelRegistry, on_delete=models.SET_NULL, null=True, blank=True)

class AIRecommendation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    module = models.CharField(max_length=100)
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    
    related_vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, null=True, blank=True)
    related_driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, null=True, blank=True)
    related_trip = models.ForeignKey('trips.Trip', on_delete=models.CASCADE, null=True, blank=True)
    related_route = models.ForeignKey('routes.Route', on_delete=models.CASCADE, null=True, blank=True)
    
    recommendation_type = models.CharField(max_length=100)
    summary = models.TextField()
    full_response = models.TextField()
    
    severity = models.CharField(max_length=20, blank=True, null=True)
    confidence = models.FloatField(blank=True, null=True)
    evidence_metadata = models.JSONField(blank=True, null=True)
    
    model = models.ForeignKey(AIModelRegistry, on_delete=models.SET_NULL, null=True, blank=True)
    
    status = models.CharField(max_length=50, default='GENERATED') # GENERATED, REVIEWED, ACCEPTED, REJECTED
    feedback = models.CharField(max_length=50, blank=True, null=True) # HELPFUL, UNHELPFUL, INCORRECT
    feedback_notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

class AIAuditLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True)
    feature = models.CharField(max_length=100)
    entities_accessed = models.JSONField()
    response_status = models.CharField(max_length=50)
    latency_ms = models.IntegerField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
