from django.contrib import admin
from .models import Company, Lead, CRMActivity

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'domain', 'industry')


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'company_name', 'email', 'estimated_value', 'lead_score', 'status', 'source')
    list_filter = ('status', 'source', 'created_at')
    search_fields = ('name', 'company_name', 'email')
    list_editable = ('status', 'lead_score')


@admin.register(CRMActivity)
class CRMActivityAdmin(admin.ModelAdmin):
    list_display = ('lead', 'activity_type', 'user', 'timestamp')
