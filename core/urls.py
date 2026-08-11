from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('process/', views.ProcessView.as_view(), name='process'),
    path('search/', views.GlobalSearchView.as_view(), name='search'),
    path('subscribe/', views.subscribe_newsletter, name='subscribe'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
]
