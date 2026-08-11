from rest_framework import serializers
from accounts.models import User
from portfolio.models import Project, Category, Technology
from services.models import Service
from team.models import TeamMember
from testimonials.models import Testimonial
from blog.models import BlogPost
from proposals.models import Proposal
from project_management.models import Task
from notifications.models import Notification
from contact.models import ContactMessage

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'company', 'avatar']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description']


class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ['id', 'name', 'slug', 'category']


class ProjectSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'short_description', 'client', 
            'category', 'technologies', 'completion_date', 'project_duration',
            'problem_statement', 'solution', 'results', 'is_featured'
        ]


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'title', 'slug', 'short_description', 'full_description', 'icon_name']


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ['id', 'name', 'slug', 'role', 'bio', 'skills', 'experience_years', 'github_url', 'linkedin_url']


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = ['id', 'client_name', 'client_title', 'company', 'review', 'rating']


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'slug', 'excerpt', 'published_at', 'reading_time_minutes', 'views_count']


class ProposalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proposal
        fields = ['id', 'title', 'slug', 'client_name', 'company', 'total_cost', 'status', 'version']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'priority', 'status', 'estimated_hours', 'logged_hours', 'deadline']


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'category', 'priority', 'is_read', 'created_at']


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'company', 'service_interested', 'project_budget', 'project_description', 'created_at']
