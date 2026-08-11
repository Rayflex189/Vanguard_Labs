from django.db import models
from django.conf import settings

class Company(models.Model):
    name = models.CharField(max_length=150)
    domain = models.CharField(max_length=150, blank=True)
    industry = models.CharField(max_length=100, default='Technology')
    address = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.name


class Lead(models.Model):
    STATUS_CHOICES = [
        ('new', 'New Lead'),
        ('qualified', 'Qualified Opportunity'),
        ('proposal_sent', 'Proposal Sent'),
        ('negotiation', 'Negotiation'),
        ('won', 'Closed Won'),
        ('lost', 'Closed Lost'),
    ]

    SOURCE_CHOICES = [
        ('website', 'Website Inquiry'),
        ('referral', 'Client Referral'),
        ('linkedin', 'LinkedIn Outreach'),
        ('event', 'Webinar / Event'),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, blank=True, related_name='leads')
    company_name = models.CharField(max_length=150, blank=True)
    
    source = models.CharField(max_length=50, choices=SOURCE_CHOICES, default='website')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='new')
    
    estimated_value = models.DecimalField(max_digits=12, decimal_places=2, default=20000.00)
    lead_score = models.IntegerField(default=65, help_text='Score 0-100')
    notes = models.TextField(blank=True)
    
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='crm_leads')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.company_name or self.company}) - {self.get_status_display()}"


class CRMActivity(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='activities')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    activity_type = models.CharField(max_length=50, choices=[
        ('call', 'Phone Call'),
        ('meeting', 'Discovery Meeting'),
        ('note', 'Internal Note'),
        ('email', 'Email Sent'),
    ])
    summary = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
