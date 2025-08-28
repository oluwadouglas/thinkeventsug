import time
from django import template
from django.templatetags.static import static

register = template.Library()

@register.simple_tag
def static_cached(path):
    """
    Generate a static URL with cache-busting parameter.
    Usage: {% static_cached 'images/logo.png' %}
    """
    # Get the static URL and add timestamp for cache busting
    static_url = static(path)
    timestamp = int(time.time())
    return f"{static_url}?v={timestamp}"
