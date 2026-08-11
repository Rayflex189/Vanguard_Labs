from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.views.generic import TemplateView, View
from django.db.models import Q
from django.contrib import messages

from .models import SiteSettings, CompanyStats, FAQ, NewsletterSubscriber
from portfolio.models import Project, Category, Technology
from services.models import Service
from team.models import TeamMember
from testimonials.models import Testimonial
from blog.models import BlogPost

class HomeView(TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_projects'] = Project.objects.filter(is_featured=True)[:6]
        if not context['featured_projects'].exists():
            context['featured_projects'] = Project.objects.all()[:6]
            
        context['categories'] = Category.objects.all()
        context['services'] = Service.objects.filter(is_active=True)[:10]
        context['team_members'] = TeamMember.objects.filter(is_featured=True)[:8]
        context['testimonials'] = Testimonial.objects.filter(is_featured=True)[:6]
        context['latest_posts'] = BlogPost.objects.filter(status='published')[:3]
        context['faqs'] = FAQ.objects.all()[:8]
        context['technologies'] = Technology.objects.all()[:16]
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team_members'] = TeamMember.objects.all()
        context['stats'] = CompanyStats.objects.all()
        return context


class ProcessView(TemplateView):
    template_name = 'core/process.html'


class GlobalSearchView(View):
    def get(self, request):
        query = request.GET.get('q', '').strip()
        projects = []
        services = []
        posts = []
        team = []

        if query:
            projects = Project.objects.filter(
                Q(title__icontains=query) | Q(short_description__icontains=query) | Q(problem_statement__icontains=query)
            )
            services = Service.objects.filter(
                Q(title__icontains=query) | Q(short_description__icontains=query)
            )
            posts = BlogPost.objects.filter(
                Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(content__icontains=query),
                status='published'
            )
            team = TeamMember.objects.filter(
                Q(name__icontains=query) | Q(role__icontains=query) | Q(skills__icontains=query)
            )

        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json':
            data = {
                'query': query,
                'projects': [{'title': p.title, 'url': p.get_absolute_url(), 'category': p.category.name} for p in projects[:5]],
                'services': [{'title': s.title, 'url': '/services/'} for s in services[:4]],
                'posts': [{'title': b.title, 'url': b.get_absolute_url()} for b in posts[:4]],
                'team': [{'name': t.name, 'role': t.role, 'url': '/team/'} for t in team[:3]],
            }
            return JsonResponse(data)

        context = {
            'query': query,
            'projects': projects,
            'services': services,
            'posts': posts,
            'team': team,
            'total_results': len(projects) + len(services) + len(posts) + len(team)
        }
        return render(request, 'core/search_results.html', context)


def subscribe_newsletter(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email and '@' in email:
            sub, created = NewsletterSubscriber.objects.get_or_create(email=email)
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'success', 'message': 'Thank you for subscribing to Vanguard Labs insights!'})
            messages.success(request, 'Thank you for subscribing!')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'error', 'message': 'Please enter a valid email address.'}, status=400)
            messages.error(request, 'Invalid email address.')
    return redirect('core:home')


def robots_txt(request):
    content = """User-agent: *
Allow: /
Disallow: /admin/
Disallow: /dashboard/

Sitemap: http://127.0.0.1:8000/sitemap.xml
"""
    return HttpResponse(content, content_type="text/plain")


def sitemap_xml(request):
    projects = Project.objects.all()
    posts = BlogPost.objects.filter(status='published')
    
    urls = [
        {'loc': '/', 'priority': '1.0'},
        {'loc': '/portfolio/', 'priority': '0.9'},
        {'loc': '/services/', 'priority': '0.8'},
        {'loc': '/team/', 'priority': '0.7'},
        {'loc': '/blog/', 'priority': '0.8'},
        {'loc': '/contact/', 'priority': '0.9'},
        {'loc': '/process/', 'priority': '0.7'},
        {'loc': '/about/', 'priority': '0.7'},
    ]
    for p in projects:
        urls.append({'loc': f'/portfolio/{p.slug}/', 'priority': '0.8'})
    for b in posts:
        urls.append({'loc': f'/blog/{b.slug}/', 'priority': '0.7'})

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9">\n'
    for u in urls:
        xml += f"  <url>\n    <loc>http://127.0.0.1:8000{u['loc']}</loc>\n    <priority>{u['priority']}</priority>\n  </url>\n"
    xml += '</urlset>'
    return HttpResponse(xml, content_type="application/xml")
