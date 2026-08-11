from django.db import models
from django.utils.text import slugify

class Event(models.Model):
    TYPE_CHOICES = [
        ('webinar', 'Live Webinar'),
        ('workshop', 'Engineering Workshop'),
        ('meetup', 'Community Meetup'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    event_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='webinar')
    start_time = models.DateTimeField()
    location_or_link = models.CharField(max_length=250, default='Online Stream (Zoom/YouTube)')
    description = models.TextField()
    is_upcoming = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.get_event_type_display()})"


class EventRegistration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    name = models.CharField(max_length=150)
    email = models.EmailField()
    company = models.CharField(max_length=150, blank=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} registered for {self.event.title}"
