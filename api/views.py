from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from accounts.models import User
from portfolio.models import Project
from services.models import Service
from team.models import TeamMember
from testimonials.models import Testimonial
from blog.models import BlogPost
from proposals.models import Proposal
from project_management.models import Task
from notifications.models import Notification
from contact.models import ContactMessage

from .serializers import (
    UserSerializer, ProjectSerializer, ServiceSerializer, 
    TeamMemberSerializer, TestimonialSerializer, BlogPostSerializer,
    ProposalSerializer, TaskSerializer, NotificationSerializer, ContactMessageSerializer
)

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer


class TestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BlogPost.objects.filter(status='published')
    serializer_class = BlogPostSerializer


class ProposalViewSet(viewsets.ModelViewSet):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer
    permission_classes = [permissions.IsAuthenticated]


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]


class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user)


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.IsAdminUser]


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_root_view(request):
    return Response({
        'status': 'Vanguard Labs REST API v1 Active',
        'documentation': '/api/v1/docs/',
        'version': '1.0.0',
        'auth_token_endpoint': '/api/v1/auth/token/',
        'endpoints': [
            '/api/v1/projects/',
            '/api/v1/services/',
            '/api/v1/team/',
            '/api/v1/testimonials/',
            '/api/v1/blog/',
            '/api/v1/proposals/',
            '/api/v1/tasks/',
            '/api/v1/notifications/',
        ]
    })
