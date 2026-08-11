from django.db import models
from portfolio.models import Project, Technology

class Client(models.Model):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to='clients/logos/', blank=True, null=True)
    website_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    client_name = models.CharField(max_length=150)
    client_title = models.CharField(max_length=150, help_text='e.g. Chief Technology Officer')
    company = models.CharField(max_length=150)
    photo = models.ImageField(upload_to='testimonials/photos/', blank=True, null=True)
    
    review = models.TextField()
    rating = models.PositiveIntegerField(default=5, help_text='Rating out of 5 stars')
    
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, related_name='testimonials')
    technologies = models.ManyToManyField(Technology, blank=True)
    
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return f"Testimonial from {self.client_name} ({self.company})"
