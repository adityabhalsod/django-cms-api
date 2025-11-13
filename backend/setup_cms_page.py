"""
Script to create initial CMS page
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangocms_project.settings')
django.setup()

from cms.api import create_page
from cms.models import Page
from django.contrib.auth import get_user_model

User = get_user_model()

# Check if page already exists
if not Page.objects.exists():
    print("Creating initial CMS page...")
    
    # Get admin user
    try:
        admin_user = User.objects.get(username='admin')
    except User.DoesNotExist:
        admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Created admin user")
    
    # Create home page
    home_page = create_page(
        title='Home',
        template='home.html',
        language='en',
        created_by=admin_user,
        in_navigation=True,
        soft_root=False,
    )
    
    # Publish the page using the new API
    from cms.models import PageContent
    page_content = PageContent.objects.filter(page=home_page, language='en').first()
    if page_content:
        from cms.operations import publish_page
        publish_page(page_content, admin_user, 'en')
        print(f"✅ Created and published home page: {home_page.get_absolute_url('en')}")
    else:
        print(f"✅ Created home page: {home_page.get_absolute_url('en')}")
    
    print("✅ Django CMS is ready to use!")
else:
    print("ℹ️  CMS page already exists")
