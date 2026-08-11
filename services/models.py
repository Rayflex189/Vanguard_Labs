from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.TextField(help_text='Summary displayed on interactive service cards')
    full_description = models.TextField(help_text='Detailed breakdown of service scope and architecture')
    icon_name = models.CharField(max_length=100, default='code-bracket', help_text='Heroicon name identifier')
    features = models.TextField(help_text='Newline-separated list of key features/deliverables')
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_features_list(self):
        return [f.strip() for f in self.features.split('\n') if f.strip()]

    def __str__(self):
        return self.title
