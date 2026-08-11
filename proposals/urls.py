from django.urls import path
from . import views

app_name = 'proposals'

urlpatterns = [
    path('', views.ProposalListView.as_view(), name='proposal_list'),
    path('<slug:slug>/', views.ProposalDetailView.as_view(), name='proposal_detail'),
    path('<uuid:pk>/duplicate/', views.duplicate_proposal, name='proposal_duplicate'),
]
