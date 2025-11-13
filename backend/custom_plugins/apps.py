from django.apps import AppConfig


class CustomPluginsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'custom_plugins'
    verbose_name = 'Custom CMS Plugins'
