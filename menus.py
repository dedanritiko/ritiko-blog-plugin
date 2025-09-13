"""
Blog Plugin Menu Items

Defines menu items for the blog plugin using the simplified API.
"""
from core.plugin_menus import create_menu

# Create blog menu using the simplified API
menu = create_menu("blog_plugin", section="content")

# Add Blog menu item
menu.add_item(
    name="Blog",
    url_name="blog_plugin:blog",
    icon="fas fa-article",
    order=10,
    tooltip="View blog",
)

menu.add_item(
    name="Blog 2",
    url_name="blog_plugin:blog",
    icon="fas fa-store",
    order=1,
    tooltip="View blog",
)

# Register the menu
menu.register()
