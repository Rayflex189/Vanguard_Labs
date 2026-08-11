from django.contrib import admin
from django.utils.html import format_html
from .models import TeamMember

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'photo_preview', 'experience_years', 'order', 'is_featured')
    list_filter = ('is_featured',)
    search_fields = ('name', 'role', 'skills', 'bio')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order', 'is_featured')

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height: 40px; width: 40px; border-radius: 50%; object-fit: cover;" />', obj.photo.url)
        return "No Photo"
    photo_preview.short_description = "Photo"
