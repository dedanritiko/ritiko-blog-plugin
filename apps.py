from core.plugin_app_config import PluginAppConfig


class BlogPluginConfig(PluginAppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "plugins.blog_plugin"
    verbose_name = "Blog Plugin"
