from django.contrib import admin
from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'company', 'service_interested', 'project_budget', 'timeline', 'created_at', 'is_read')
    list_filter = ('is_read', 'project_budget', 'service_interested', 'timeline', 'created_at')
    search_fields = ('name', 'email', 'company', 'project_description')
    list_editable = ('is_read',)
    readonly_fields = ('created_at',)
    
    actions = ['mark_as_read', 'mark_as_unread']

    @admin.action(description='Mark selected inquiries as Read')
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)

    @admin.action(description='Mark selected inquiries as Unread')
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
