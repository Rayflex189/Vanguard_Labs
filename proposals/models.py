import uuid
from django.db import models
from django.utils.text import slugify
from portfolio.models import Project

class ProposalTemplate(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=100, default='Web Development')
    default_scope = models.TextField()
    default_terms = models.TextField()

    def __str__(self):
        return self.name


class Proposal(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('pending', 'Pending Client Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('archived', 'Archived'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    
    client_name = models.CharField(max_length=150)
    client_email = models.EmailField()
    company = models.CharField(max_length=150)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, related_name='proposals')
    
    cover_headline = models.CharField(max_length=250, default='Enterprise Engineering & Architectural Proposal')
    company_intro = models.TextField(default='Vanguard Labs is an elite software engineering studio specializing in high-performance web platforms, AI systems, and cloud architecture.')
    scope_of_work = models.TextField()
    timeline_weeks = models.PositiveIntegerField(default=8)
    deliverables = models.TextField(help_text='Newline-separated list of deliverables')
    tech_stack = models.CharField(max_length=300, default='Python, Django 5.x, PostgreSQL, Redis, WhiteNoise, Tailwind CSS')
    
    total_cost = models.DecimalField(max_digits=12, decimal_places=2, default=25000.00)
    payment_terms = models.TextField(default='50% initial deposit upon contract execution, 50% upon final production deployment.')
    terms_and_conditions = models.TextField(default='All source code and intellectual property produced under this contract will transfer to client upon final payment settlement.')
    
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')
    version = models.PositiveIntegerField(default=1)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.company}-{self.title}")[:50]
        super().save(*args, **kwargs)

    def get_deliverables_list(self):
        return [d.strip() for d in self.deliverables.split('\n') if d.strip()]

    def __str__(self):
        return f"{self.title} – {self.company} ({self.get_status_display()})"
