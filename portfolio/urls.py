from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.ProjectListView.as_view(), name='project_list'),
    path('api/search/', views.api_projects_search, name='api_search'),
    path('<slug:slug>/', views.ProjectDetailView.as_view(), name='case_study'),
]
