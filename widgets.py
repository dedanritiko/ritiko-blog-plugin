"""
Blog Plugin Widgets
Registers widgets for the blog plugin to be displayed in various zones.
"""
from core.plugin_widgets import Widget, plugin_widget_registry


def get_recent_posts_context(request):
    """Context processor for recent blog posts widget."""
    from .models import BlogPost

    recent_posts = BlogPost.objects.filter(is_published=True).order_by("-created_at")[
        :3
    ]
    return {"recent_posts": recent_posts}


# Register blog widget
plugin_widget_registry.register_widget(
    widget=Widget(
        name="recent_blog_posts",
        plugin_id="blog_plugin",
        template="widgets/recent_posts.html",
        context_processor=get_recent_posts_context,
        zone_compatible=["dashboard_top", "dashboard_bottom"],
        priority=5,
        css_classes="blog-widget recent-posts",
    ),
    zones=["dashboard_top"],
)
