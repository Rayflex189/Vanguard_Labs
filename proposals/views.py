from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Proposal

class ProposalListView(ListView):
    model = Proposal
    template_name = 'proposals/proposal_list.html'
    context_object_name = 'proposals'


class ProposalDetailView(DetailView):
    model = Proposal
    template_name = 'proposals/proposal_detail.html'
    context_object_name = 'proposal'
    slug_field = 'slug'


@login_required
def duplicate_proposal(request, pk):
    original = get_object_or_404(Proposal, pk=pk)
    copy = Proposal.objects.get(pk=original.pk)
    copy.pk = None
    copy.title = f"{original.title} (Copy)"
    copy.slug = ""
    copy.version += 1
    copy.status = 'draft'
    copy.save()
    messages.success(request, f'Duplicated proposal "{original.title}" successfully as draft v{copy.version}.')
    return redirect('proposals:proposal_detail', slug=copy.slug)
