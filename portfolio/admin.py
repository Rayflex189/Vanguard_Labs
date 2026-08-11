from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Technology, Project, ProjectImage

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 3
    fields = ('image', 'image_preview', 'caption', 'order')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height: 60px; border-radius: 6px;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = "Preview"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order',)


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'slug')
    list_filter = ('category',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'category', 'cover_preview', 'is_featured', 'order', 'completion_date')
    list_filter = ('category', 'is_featured', 'technologies')
    search_fields = ('title', 'client', 'short_description', 'problem_statement')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_featured', 'order')
    filter_horizontal = ('technologies',)
    inlines = [ProjectImageInline]
    
    fieldsets = (
        ('Basic Project Info', {
            'fields': ('title', 'slug', 'category', 'client', 'project_duration', 'completion_date', 'is_featured', 'order')
        }),
        ('Media & Links', {
            'fields': ('cover_image', 'live_demo_link', 'github_link', 'technologies')
        }),
        ('Short & Full Summary', {
            'fields': ('short_description', 'description')
        }),
        ('Detailed Case Study Sections', {
            'classes': ('collapse',),
            'fields': (
                'problem_statement', 'research_insights', 'wireframe_notes', 
                'solution', 'process_description', 'challenges', 
                'lessons_learned', 'results', 'client_feedback'
            )
        }),
    )

    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="height: 45px; width: 70px; object-fit: cover; border-radius: 4px;" />', obj.cover_image.url)
        return "No Image"
    cover_preview.short_description = "Cover"

    actions = ['make_featured', 'remove_featured']

    @admin.action(description='Mark selected projects as featured')
    def make_featured(self, request, queryset):
        queryset.update(is_featured=True)

    @admin.action(description='Remove selected projects from featured')
    def remove_featured(self, request, queryset):
        queryset.update(is_featured=False)
