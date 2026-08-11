import markdown
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name='markdown_to_html')
def markdown_to_html(value):
    if not value:
        return ""
    html = markdown.markdown(value, extensions=['extra', 'codehilite', 'toc'])
    return mark_safe(html)

@register.filter(name='split')
def split(value, arg):
    """Splits string by delimiter."""
    if not value:
        return []
    return [item.strip() for item in value.split(arg) if item.strip()]

@register.filter(name='reading_time')
def reading_time(value):
    """Estimates reading time in minutes."""
    if not value:
        return "1 min read"
    words = len(value.split())
    minutes = round(words / 200)
    return f"{max(1, minutes)} min read"
