from django.contrib import admin
from .models import Milestone, Sprint, Task, TimeLog, ProjectExpense

@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'due_date', 'is_completed')
    list_filter = ('is_completed', 'project')


@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):
    list_display = ('name', 'project', 'start_date', 'end_date', 'is_active')
    list_filter = ('is_active', 'project')


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'assigned_to', 'priority', 'status', 'deadline')
    list_filter = ('status', 'priority', 'project')
    search_fields = ('title', 'project__title')
    list_editable = ('status', 'priority')


@admin.register(TimeLog)
class TimeLogAdmin(admin.ModelAdmin):
    list_display = ('task', 'user', 'hours', 'logged_at')


@admin.register(ProjectExpense)
class ProjectExpenseAdmin(admin.ModelAdmin):
    list_display = ('description', 'project', 'amount', 'category', 'date')
