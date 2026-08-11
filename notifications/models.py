from django.db import models
from django.conf import settings

class Notification(models.Model):
    CATEGORY_CHOICES = [
        ('project', 'Project Update'),
        ('proposal', 'Proposal Event'),
        ('security', 'Security Alert'),
        ('system', 'System Notification'),
    ]

    PRIORITY_CHOICES = [
        ('normal', 'Normal'),
        ('high', 'High Priority'),
    ]

    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    link = models.CharField(max_length=300, blank=True)
    
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='system')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='normal')
    is_read = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification for {self.recipient.email}: {self.title}"
