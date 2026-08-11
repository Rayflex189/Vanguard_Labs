from django.contrib import admin
from .models import ProposalTemplate, Proposal

@admin.register(ProposalTemplate)
class ProposalTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')


@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ('title', 'client_name', 'company', 'total_cost', 'status', 'version', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'client_name', 'company', 'scope_of_work')
    prepopulated_fields = {'slug': ('company', 'title')}
    list_editable = ('status',)
