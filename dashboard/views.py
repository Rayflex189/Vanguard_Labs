from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, View
from django.http import JsonResponse, HttpResponseRedirect
from django.urls import reverse

from portfolio.models import Project
from contact.models import ContactMessage
from blog.models import BlogPost
from team.models import TeamMember
from testimonials.models import Testimonial

@method_decorator(staff_member_required, name='dispatch')
class DashboardOverviewView(TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Analytics metrics
        context['total_projects'] = Project.objects.count()
        context['total_messages'] = ContactMessage.objects.count()
        context['unread_messages'] = ContactMessage.objects.filter(is_read=False).count()
        context['total_posts'] = BlogPost.objects.count()
        context['total_team'] = TeamMember.objects.count()
        context['total_testimonials'] = Testimonial.objects.count()
        
        # Recent data feeds
        context['recent_messages'] = ContactMessage.objects.all()[:8]
        context['recent_projects'] = Project.objects.all()[:5]
        context['recent_posts'] = BlogPost.objects.all()[:5]

        return context

@staff_member_required
def toggle_message_read(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.is_read = not msg.is_read
    msg.save()
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'status': 'success', 'is_read': msg.is_read})
    return redirect('dashboard:index')
