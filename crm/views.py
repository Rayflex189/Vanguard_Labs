from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from .models import Lead, CRMActivity

@staff_member_required
def crm_pipeline_view(request):
    leads = Lead.objects.all()
    pipeline_total = leads.exclude(status='lost').aggregate(Sum('estimated_value'))['estimated_value__sum'] or 0

    new_leads = leads.filter(status='new')
    qualified = leads.filter(status='qualified')
    proposal_sent = leads.filter(status='proposal_sent')
    negotiation = leads.filter(status='negotiation')
    won = leads.filter(status='won')

    context = {
        'pipeline_total': pipeline_total,
        'new_leads': new_leads,
        'qualified': qualified,
        'proposal_sent': proposal_sent,
        'negotiation': negotiation,
        'won': won,
        'total_leads_count': leads.count(),
    }
    return render(request, 'crm/pipeline.html', context)
