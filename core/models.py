from django.db import models

class SiteSettings(models.Model):
    site_title = models.CharField(max_length=200, default='Vanguard Labs')
    tagline = models.CharField(max_length=300, default="Building Tomorrow's Digital Experiences.")
    company_description = models.TextField(default='Vanguard Labs is an elite digital engineering studio building state-of-the-art web platforms, AI applications, LMS platforms, and custom software.')
    hero_heading = models.CharField(max_length=300, default='We Craft High-Performance Digital Products')
    hero_subheading = models.TextField(default='Pioneering software architecture, futuristic UI/UX design, and AI integration for visionary brands worldwide.')
    
    # Mission & Vision
    mission = models.TextField(default='To empower forward-thinking enterprises with scalable, highly secure, and visually breathtaking digital solutions.')
    vision = models.TextField(default='To become the global benchmark for creative digital engineering and next-generation software craft.')
    
    # Contact Info
    contact_email = models.EmailField(default='hello@vanguardlabs.io')
    contact_phone = models.CharField(max_length=50, default='+1 (800) 555-VANGUARD')
    address = models.TextField(default='100 Tech Vanguard Way, Suite 500, Innovation District')
    
    # Social Links
    github_url = models.URLField(default='https://github.com')
    linkedin_url = models.URLField(default='https://linkedin.com')
    twitter_url = models.URLField(default='https://twitter.com')
    instagram_url = models.URLField(default='https://instagram.com')

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_title


class CompanyStats(models.Model):
    label = models.CharField(max_length=100) # e.g. "Projects Completed"
    value = models.IntegerField(default=0) # e.g. 120
    suffix = models.CharField(max_length=20, default='+', blank=True) # e.g. "+"
    prefix = models.CharField(max_length=20, blank=True)
    icon = models.CharField(max_length=100, default='heroicons-outline:code', help_text='Icon identifier')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = 'Company Statistic'
        verbose_name_plural = 'Company Statistics'

    def __str__(self):
        return f"{self.label}: {self.prefix}{self.value}{self.suffix}"


class FAQ(models.Model):
    CATEGORY_CHOICES = [
        ('general', 'General'),
        ('process', 'Process & Timeline'),
        ('pricing', 'Pricing & Engagements'),
        ('technical', 'Technical & Stack'),
    ]

    question = models.CharField(max_length=300)
    answer = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='general')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'question']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = 'Newsletter Subscriber'
        verbose_name_plural = 'Newsletter Subscribers'

    def __str__(self):
        return self.email
