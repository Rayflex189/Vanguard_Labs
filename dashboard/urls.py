from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.DashboardOverviewView.as_view(), name='index'),
    path('message/<int:pk>/toggle-read/', views.toggle_message_read, name='toggle_message_read'),
]
