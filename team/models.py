from django.db import models
from django.utils.text import slugify

class TeamMember(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    role = models.CharField(max_length=150, help_text='e.g. Principal AI Architect & Co-Founder')
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    bio = models.TextField()
    skills = models.CharField(max_length=300, help_text='Comma-separated skills, e.g. Python, Django, PyTorch, React, Cloud')
    experience_years = models.PositiveIntegerField(default=5, help_text='Years of engineering experience')
    
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    portfolio_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def __str__(self):
        return f"{self.name} - {self.role}"
