from django.urls import path
from . import views

app_name = 'crm'

urlpatterns = [
    path('pipeline/', views.crm_pipeline_view, name='pipeline'),
]
