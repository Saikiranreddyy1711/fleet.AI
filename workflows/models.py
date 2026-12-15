import uuid
from django.db import models
from django.conf import settings

class Workflow(models.Model):
    """
    Enterprise workflow tracking (e.g. Maintenance Approval, Expense Approval).
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACTIVE = 'ACTIVE', 'Active'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED', 'Failed'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    workflow_type = models.CharField(max_length=100) # e.g., 'MAINTENANCE_APPROVAL'
    
    # Polymorphic-ish reference to related object (e.g. MaintenanceRecord ID)
    related_object_id = models.CharField(max_length=255, null=True, blank=True)
    
    status = models.CharField(max_length=50, choices=Status.choices, default=Status.PENDING)
    priority = models.CharField(max_length=20, default='MEDIUM')
    
    initiated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='initiated_workflows')
    current_owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_workflows')
    
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    due_at = models.DateTimeField(null=True, blank=True)
    
    metadata = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.name} - {self.status}"

class WorkflowStep(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE, related_name='steps')
    name = models.CharField(max_length=255)
    sequence = models.IntegerField(default=1)
    
    assigned_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=50, choices=Workflow.Status.choices, default=Workflow.Status.PENDING)
    
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['sequence']

    def __str__(self):
        return f"{self.workflow.name} - Step {self.sequence}: {self.name}"
