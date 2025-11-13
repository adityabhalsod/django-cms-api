"""
WSGI config for djangocms_project.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangocms_project.settings')

application = get_wsgi_application()
