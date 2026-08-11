from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Vanguard Labs Control Center"
admin.site.site_title = "Vanguard Labs Admin"
admin.site.index_title = "Enterprise System Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('core.urls')),
    path('portfolio/', include('portfolio.urls')),
    path('services/', include('services.urls')),
    path('team/', include('team.urls')),
    path('contact/', include('contact.urls')),
    path('blog/', include('blog.urls')),
    path('testimonials/', include('testimonials.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('portal/', include('portal.urls')),
    path('proposals/', include('proposals.urls')),
    path('projects/', include('project_management.urls')),
    path('analytics/', include('analytics.urls')),
    path('crm/', include('crm.urls')),
    path('workspace/', include('workspace.urls')),
    path('api/v1/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
