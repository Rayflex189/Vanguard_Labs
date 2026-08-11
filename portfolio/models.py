from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, default='heroicons-outline:folder', help_text='Heroicon or FontAwesome identifier')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Technology(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    icon_name = models.CharField(max_length=100, default='code', help_text='Devicon or SVG icon name')
    category = models.CharField(max_length=50, default='Backend', choices=[
        ('Frontend', 'Frontend'),
        ('Backend', 'Backend'),
        ('Database', 'Database'),
        ('Cloud', 'Cloud & DevOps'),
        ('AI', 'AI & Data Science'),
        ('Mobile', 'Mobile'),
    ])

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Technologies'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.TextField(help_text='Brief summary for cards')
    description = models.TextField(help_text='Full markdown-supported description')
    client = models.CharField(max_length=150, help_text='Client name or organization')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='projects')
    technologies = models.ManyToManyField(Technology, related_name='projects')
    completion_date = models.DateField(blank=True, null=True)
    project_duration = models.CharField(max_length=100, default='3 Months', help_text='e.g. 8 Weeks, 4 Months')
    
    cover_image = models.ImageField(upload_to='projects/covers/', blank=True, null=True)
    live_demo_link = models.URLField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    
    # Case Study Detailed Fields
    problem_statement = models.TextField(blank=True, help_text='What challenge did the client face?')
    research_insights = models.TextField(blank=True, help_text='Market research and key user insights')
    wireframe_notes = models.TextField(blank=True, help_text='UX strategy and design system architecture')
    solution = models.TextField(blank=True, help_text='The engineered solution delivered')
    process_description = models.TextField(blank=True, help_text='Discovery, Sprint breakdown, CI/CD deployment pipeline')
    challenges = models.TextField(blank=True, help_text='Key technical bottlenecks overcome')
    lessons_learned = models.TextField(blank=True, help_text='Key takeaways and architecture learnings')
    results = models.TextField(blank=True, help_text='Metrics, performance boosts, conversion gains')
    client_feedback = models.TextField(blank=True, help_text='Direct quote from client stakeholder')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:case_study', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.project.title} - Image {self.id}"
