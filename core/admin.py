from django.contrib import admin
from .models import SiteSettings, CompanyStats, FAQ, NewsletterSubscriber

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_title', 'tagline', 'contact_email', 'contact_phone')
    fieldsets = (
        ('Branding & Tagline', {
            'fields': ('site_title', 'tagline', 'company_description', 'hero_heading', 'hero_subheading')
        }),
        ('Mission & Vision', {
            'fields': ('mission', 'vision')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'contact_phone', 'address')
        }),
        ('Social Links', {
            'fields': ('github_url', 'linkedin_url', 'twitter_url', 'instagram_url')
        }),
    )

    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)


@admin.register(CompanyStats)
class CompanyStatsAdmin(admin.ModelAdmin):
    list_display = ('label', 'prefix', 'value', 'suffix', 'order')
    list_editable = ('order', 'value')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order')
    list_filter = ('category',)
    search_fields = ('question', 'answer')
    list_editable = ('order', 'category')


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_at', 'is_active')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)
    actions = ['mark_active', 'mark_inactive']

    @admin.action(description='Mark selected as active')
    def mark_active(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description='Mark selected as inactive')
    def mark_inactive(self, request, queryset):
        queryset.update(is_active=False)
