from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView
from django.http import JsonResponse
from .models import Task, Milestone, Sprint, ProjectExpense
from portfolio.models import Project

@login_required
def kanban_board_view(request):
    tasks = Task.objects.select_related('project', 'assigned_to').all()
    todo_tasks = tasks.filter(status='todo')
    in_progress_tasks = tasks.filter(status='in_progress')
    in_review_tasks = tasks.filter(status='in_review')
    completed_tasks = tasks.filter(status='completed')

    context = {
        'todo_tasks': todo_tasks,
        'in_progress_tasks': in_progress_tasks,
        'in_review_tasks': in_review_tasks,
        'completed_tasks': completed_tasks,
        'projects': Project.objects.all(),
    }
    return render(request, 'project_management/kanban.html', context)

@login_required
def update_task_status_api(request, task_id):
    if request.method == 'POST':
        new_status = request.POST.get('status')
        task = get_object_or_404(Task, id=task_id)
        if new_status in dict(Task.STATUS_CHOICES):
            task.status = new_status
            task.save()
            return JsonResponse({'status': 'success', 'task_id': task.id, 'new_status': new_status})
    return JsonResponse({'status': 'error'}, status=400)
