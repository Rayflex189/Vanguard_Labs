from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.http import JsonResponse
from django.db.models import Q
from .models import Project, Category, Technology

class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/project_list.html'
    context_object_name = 'projects'
    paginate_by = 12

    def get_queryset(self):
        queryset = Project.objects.select_related('category').prefetch_related('technologies').all()
        category_slug = self.request.GET.get('category')
        search_query = self.request.GET.get('q')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(short_description__icontains=search_query) |
                Q(client__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['active_category'] = self.request.GET.get('category', '')
        context['search_query'] = self.request.GET.get('q', '')
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/case_study.html'
    context_object_name = 'project'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.object
        context['gallery_images'] = project.gallery.all()
        context['related_projects'] = Project.objects.filter(
            category=project.category
        ).exclude(id=project.id)[:3]
        
        # Next Project navigation
        next_project = Project.objects.filter(id__gt=project.id).order_by('id').first()
        if not next_project:
            next_project = Project.objects.order_by('id').first()
        context['next_project'] = next_project
        return context


def api_projects_search(request):
    category_slug = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()

    projects = Project.objects.select_related('category').prefetch_related('technologies').all()

    if category_slug and category_slug != 'all':
        projects = projects.filter(category__slug=category_slug)

    if query:
        projects = projects.filter(
            Q(title__icontains=query) |
            Q(short_description__icontains=query) |
            Q(client__icontains=query)
        )

    results = []
    for p in projects:
        results.append({
            'id': p.id,
            'title': p.title,
            'slug': p.slug,
            'short_description': p.short_description,
            'client': p.client,
            'category_name': p.category.name,
            'category_slug': p.category.slug,
            'cover_image': p.cover_image.url if p.cover_image else '/static/images/project-placeholder.jpg',
            'url': p.get_absolute_url(),
            'technologies': [tech.name for tech in p.technologies.all()[:4]],
            'is_featured': p.is_featured,
        })

    return JsonResponse({'projects': results, 'count': len(results)})
