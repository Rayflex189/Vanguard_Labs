from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from project_management.models import Task, TimeLog

@login_required
def employee_workspace_view(request):
    user = request.user
    assigned_tasks = Task.objects.filter(assigned_to=user)
    recent_logs = TimeLog.objects.filter(user=user)[:10]

    context = {
        'employee_user': user,
        'assigned_tasks': assigned_tasks,
        'pending_tasks_count': assigned_tasks.exclude(status='completed').count(),
        'completed_tasks_count': assigned_tasks.filter(status='completed').count(),
        'recent_logs': recent_logs,
    }
    return render(request, 'workspace/workspace.html', context)
