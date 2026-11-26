"""WSGI config for the Bharat Heritage Hub project."""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bharat_heritage.settings')

application = get_wsgi_application()
