from django.db import models

class ContactMessage(models.Model):
    BUDGET_CHOICES = [
        ('$5k-$15k', '$5,000 - $15,000'),
        ('$15k-$30k', '$15,000 - $30,000'),
        ('$30k-$50k', '$30,000 - $50,000'),
        ('$50k+', '$50,000+ Enterprise'),
    ]

    TIMELINE_CHOICES = [
        ('1month', 'Under 1 Month'),
        ('1-3months', '1 - 3 Months'),
        ('3-6months', '3 - 6 Months'),
        ('flexible', 'Flexible Schedule'),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField()
    company = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    
    project_budget = models.CharField(max_length=50, choices=BUDGET_CHOICES, default='$15k-$30k')
    service_interested = models.CharField(max_length=100, default='Web Development')
    project_description = models.TextField()
    timeline = models.CharField(max_length=50, choices=TIMELINE_CHOICES, default='1-3months')
    file_attachment = models.FileField(upload_to='inquiries/attachments/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Inquiry from {self.name} ({self.company or self.email})"
