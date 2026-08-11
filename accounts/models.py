import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('super_admin', 'Super Admin'),
        ('admin', 'Admin'),
        ('project_manager', 'Project Manager'),
        ('developer', 'Developer'),
        ('designer', 'Designer'),
        ('client', 'Client'),
        ('content_editor', 'Content Editor'),
        ('recruiter', 'Recruiter'),
        ('visitor', 'Visitor'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='visitor')
    
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True)
    company = models.CharField(max_length=150, blank=True)
    bio = models.TextField(blank=True)
    
    # Auth & Security Architecture
    two_factor_enabled = models.BooleanField(default=False)
    social_provider = models.CharField(max_length=50, blank=True, help_text='Google/GitHub placeholder')
    remember_me = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=True)
    is_deactivated = models.BooleanField(default=False)
    
    # Notification Preferences
    notify_email = models.BooleanField(default=True)
    notify_in_app = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        ordering = ['-created_at']

    def is_client(self):
        return self.role == 'client'

    def is_agency_staff(self):
        return self.role in ['super_admin', 'admin', 'project_manager', 'developer', 'designer', 'content_editor']

    def __str__(self):
        return f"{self.email} ({self.get_role_display()})"


class LoginHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='login_history')
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = 'Login Histories'

    def __str__(self):
        return f"{self.user.email} logged in at {self.timestamp}"
