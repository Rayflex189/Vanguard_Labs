from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from portfolio.models import Project
from contact.models import ContactMessage

@login_required
def client_portal_dashboard(request):
    user = request.user
    
    # Filter projects associated with client's company or name
    client_name = f"{user.first_name} {user.last_name}".strip() or user.username
    base_projects = Project.objects.filter(client__icontains=user.company) if user.company else Project.objects.filter(client__icontains=client_name)
    if not base_projects.exists():
        base_projects = Project.objects.all()

    completed_projects_count = base_projects.filter(is_featured=True).count()
    active_projects_count = base_projects.count()
    display_projects = base_projects[:6]

    context = {
        'client_user': user,
        'projects': display_projects,
        'active_projects_count': active_projects_count,
        'completed_projects_count': completed_projects_count,
        'pending_inquiries': ContactMessage.objects.filter(email=user.email),
    }
    return render(request, 'portal/dashboard.html', context)

