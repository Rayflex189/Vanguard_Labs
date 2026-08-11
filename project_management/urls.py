from django.urls import path
from . import views

app_name = 'project_management'

urlpatterns = [
    path('kanban/', views.kanban_board_view, name='kanban'),
    path('task/<int:task_id>/update-status/', views.update_task_status_api, name='task_update_status'),
]
