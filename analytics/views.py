from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse

from portfolio.models import Project, Category, Technology
from contact.models import ContactMessage
from proposals.models import Proposal
from blog.models import BlogPost

@staff_member_required
def analytics_dashboard(request):
    categories = Category.objects.all()
    cat_labels = [c.name for c in categories]
    cat_counts = [c.projects.count() for c in categories]

    technologies = Technology.objects.all()[:8]
    tech_labels = [t.name for t in technologies]
    tech_counts = [t.projects.count() for t in technologies]

    context = {
        'cat_labels': cat_labels,
        'cat_counts': cat_counts,
        'tech_labels': tech_labels,
        'tech_counts': tech_counts,
        'total_projects': Project.objects.count(),
        'total_proposals': Proposal.objects.count(),
        'total_inquiries': ContactMessage.objects.count(),
        'total_views': sum(b.views_count for b in BlogPost.objects.all()),
    }
    return render(request, 'analytics/dashboard.html', context)

@staff_member_required
def api_analytics_data(request):
    categories = Category.objects.all()
    data = {
        'categories': {
            'labels': [c.name for c in categories],
            'data': [c.projects.count() for c in categories],
        },
        'revenue_monthly': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
            'data': [35000, 48000, 62000, 75000, 90000, 110000, 125000, 140000],
        }
    }
    return JsonResponse(data)
