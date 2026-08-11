from django.contrib import admin
from django.utils.html import format_html
from .models import BlogCategory, Tag, BlogPost

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'status', 'cover_preview', 'reading_time_minutes', 'views_count', 'published_at')
    list_filter = ('status', 'category', 'is_featured', 'tags')
    search_fields = ('title', 'excerpt', 'content')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    list_editable = ('status',)

    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="height: 40px; width: 60px; object-fit: cover; border-radius: 4px;" />', obj.cover_image.url)
        return "No Cover"
    cover_preview.short_description = "Cover"
