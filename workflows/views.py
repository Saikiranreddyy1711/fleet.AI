from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Workflow, WorkflowStep

@login_required
def my_tasks(request):
    """
    Part 7: Enterprise My Tasks Inbox
    Allows users to approve/reject assigned workflows (Human-in-the-Loop).
    """
    # Fetch tasks assigned to the current user that are pending
    my_steps = WorkflowStep.objects.filter(
        assigned_user=request.user,
        status__in=[Workflow.Status.PENDING, Workflow.Status.ACTIVE]
    ).select_related('workflow')
    
    # Also fetch workflows they own that are active
    my_workflows = Workflow.objects.filter(
        current_owner=request.user,
        status__in=[Workflow.Status.PENDING, Workflow.Status.ACTIVE]
    )

    context = {
        'my_steps': my_steps,
        'my_workflows': my_workflows,
    }
    return render(request, 'workflows/my_tasks.html', context)
