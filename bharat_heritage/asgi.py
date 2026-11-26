"""ASGI config for the Bharat Heritage Hub project."""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bharat_heritage.settings')

application = get_asgi_application()
