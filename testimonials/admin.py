from django.contrib import admin
from django.utils.html import format_html
from .models import Client, Testimonial

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'website_url', 'logo_preview')

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height: 35px;" />', obj.logo.url)
        return "No Logo"


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'company', 'rating', 'photo_preview', 'order', 'is_featured')
    list_filter = ('rating', 'is_featured')
    search_fields = ('client_name', 'company', 'review')
    list_editable = ('order', 'is_featured')

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height: 35px; width: 35px; border-radius: 50%;" />', obj.photo.url)
        return "No Photo"
    photo_preview.short_description = "Photo"
