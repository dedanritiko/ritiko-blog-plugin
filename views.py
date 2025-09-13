from django.shortcuts import get_object_or_404, render

from .models import BlogPost


def blog_view(request):
    """Main blog view displaying all published posts."""
    posts = BlogPost.objects.filter(is_published=True)
    context = {"posts": posts, "title": "Blog", "page_title": "Blog"}
    return render(request, "blog.html", context)


def post_detail(request, post_id):
    """Blog post detail view."""
    post = get_object_or_404(BlogPost, id=post_id, is_published=True)
    comments = post.comments.filter(is_approved=True)
    context = {
        "post": post,
        "comments": comments,
        "title": post.title,
        "page_title": post.title,
    }
    return render(request, "blog.html", context)
