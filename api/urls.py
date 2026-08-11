from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

app_name = 'api'

router = DefaultRouter()
router.register('projects', views.ProjectViewSet, basename='project')
router.register('services', views.ServiceViewSet, basename='service')
router.register('team', views.TeamMemberViewSet, basename='team')
router.register('testimonials', views.TestimonialViewSet, basename='testimonial')
router.register('blog', views.BlogPostViewSet, basename='blog')
router.register('proposals', views.ProposalViewSet, basename='proposal')
router.register('tasks', views.TaskViewSet, basename='task')
router.register('notifications', views.NotificationViewSet, basename='notification')
router.register('inquiries', views.ContactMessageViewSet, basename='inquiry')

urlpatterns = [
    path('', views.api_root_view, name='root'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]
