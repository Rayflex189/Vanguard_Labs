from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import F, Q
from .models import BlogPost, BlogCategory, Tag

class BlogListView(ListView):
    model = BlogPost
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 9

    def get_queryset(self):
        queryset = BlogPost.objects.filter(status='published').select_related('author', 'category').prefetch_related('tags')
        category_slug = self.request.GET.get('category')
        tag_slug = self.request.GET.get('tag')
        search_query = self.request.GET.get('q')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(excerpt__icontains=search_query) |
                Q(content__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = BlogCategory.objects.all()
        context['tags'] = Tag.objects.all()
        context['active_category'] = self.request.GET.get('category', '')
        context['active_tag'] = self.request.GET.get('tag', '')
        context['search_query'] = self.request.GET.get('q', '')
        context['featured_post'] = BlogPost.objects.filter(status='published', is_featured=True).first()
        return context


class BlogDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'

    def get_object(self, queryset=None):
        post = super().get_object(queryset)
        # Increment views count
        BlogPost.objects.filter(id=post.id).update(views_count=F('views_count') + 1)
        post.refresh_from_db()
        return post

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.object
        context['related_posts'] = BlogPost.objects.filter(
            status='published',
            category=post.category
        ).exclude(id=post.id)[:3]
        return context
