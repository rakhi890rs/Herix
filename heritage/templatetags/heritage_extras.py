"""
Custom template filters for Bharat Heritage Hub.
Load them in a template with:  {% load heritage_extras %}
"""
from django import template

register = template.Library()


@register.filter
def stars(value):
    """
    Turn a rating number into star symbols.
    Example: {{ 4|stars }}  ->  ★★★★☆   and   {{ 3.6|stars }} -> ★★★★☆
    """
    try:
        filled = int(round(float(value)))
    except (TypeError, ValueError):
        return ''
    filled = max(0, min(5, filled))
    return '★' * filled + '☆' * (5 - filled)


@register.filter
def photo_url(obj):
    """
    URL of a record's photo. Falls back to the site placeholder when the record
    has no image or the file is missing, so a broken image is never shown.
    Usage: <img src="{{ state|photo_url }}">
    """
    from django.core.files.storage import default_storage
    from django.templatetags.static import static

    image = getattr(obj, 'image', None)
    if image and image.name:
        try:
            if default_storage.exists(image.name):
                return image.url
        except (OSError, ValueError):
            pass
    return static('images/placeholder.jpg')
