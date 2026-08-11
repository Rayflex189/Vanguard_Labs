from django.urls import path
from . import views

app_name = 'portal'

urlpatterns = [
    path('dashboard/', views.client_portal_dashboard, name='dashboard'),
]
