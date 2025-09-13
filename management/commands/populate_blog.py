import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from plugins.blog_plugin.models import BlogComment, BlogPost

User = get_user_model()


class Command(BaseCommand):
    help = "Populate the blog with dummy posts and comments including images"

    def add_arguments(self, parser):
        parser.add_argument(
            "--posts", type=int, default=5, help="Number of blog posts to create"
        )
        parser.add_argument(
            "--comments", type=int, default=3, help="Number of comments per post"
        )

    def handle(self, *args, **options):
        post_count = options["posts"]
        comment_count = options["comments"]

        # Get or create a user for authoring posts
        try:
            user = User.objects.first()
            if not user:
                user = User.objects.create_user(
                    username="blog_admin",
                    email="blog_admin@example.com",
                    password="password123",
                )
                self.stdout.write(self.style.SUCCESS(f"Created user: {user.username}"))
        except Exception as e:
            self.stdout.write(self.style.WARNING(f"Error getting/creating user: {e}"))
            user = None

        # Blog categories for more realistic data
        categories = ["Technology", "Health", "Travel", "Food", "Business"]

        # Lists for generating blog titles
        adjectives = [
            "Amazing",
            "Essential",
            "Ultimate",
            "Comprehensive",
            "Incredible",
            "Surprising",
        ]
        topics = ["Guide", "Tips", "Tricks", "Facts", "Secrets", "Hacks", "Insights"]

        # Create dummy blog posts
        for i in range(post_count):
            category = random.choice(categories)
            adjective = random.choice(adjectives)
            topic = random.choice(topics)

            # Create a realistic blog title
            title = f"{adjective} {category} {topic} You Need to Know"

            # Generate slug with a random suffix to ensure uniqueness
            random_suffix = random.randint(1000, 9999)
            slug = f"{slugify(title)}-{random_suffix}"

            # Generate realistic blog content with paragraphs
            paragraphs = [
                f"Welcome to our {adjective.lower()} guide on {category.lower()}. This article will provide you with essential {topic.lower()} to enhance your understanding and skills in this area.",
                f"First, let's discuss why {category} matters in today's world. With the rapid advancement of technology and changing lifestyle patterns, staying updated with the latest {category.lower()} {topic.lower()} is more important than ever.",
                f"In this comprehensive guide, we'll cover everything from basic {category.lower()} principles to advanced strategies that can help you excel. Whether you're a beginner or an expert, there's something valuable for everyone.",
                f"One of the most important aspects of {category} is understanding how it impacts your daily life. Many people underestimate the significance of proper {category.lower()} practices.",
                f"As we conclude this guide, remember that mastering {category.lower()} {topic.lower()} takes time and practice. Be patient with yourself and consistently apply what you've learned for the best results.",
            ]

            # Combine paragraphs with appropriate spacing
            content = "\n\n".join(paragraphs)

            # Get a random image URL from image services
            image_services = [
                f"https://picsum.photos/id/{random.randint(1, 200)}/800/600",  # Lorem Picsum
                f"https://source.unsplash.com/800x600/?{category.lower()}",  # Unsplash
                f"https://placeimg.com/{random.randint(800, 900)}/{random.randint(600, 700)}/{category.lower()}",  # PlaceIMG
            ]
            image_url = random.choice(image_services)

            # Create the blog post
            post = BlogPost.objects.create(
                title=title,
                content=content,
                author=user,
                image_url=image_url,
                is_published=True,
                slug=slug,
            )

            self.stdout.write(self.style.SUCCESS(f"Created blog post: {post.title}"))

            # Create comments for each post
            for j in range(comment_count):
                comment_author = f"User{random.randint(1, 100)}"

                # Generate a random comment content
                comment_templates = [
                    f"Great article! I especially liked the part about {random.choice(paragraphs).split('.')[0].lower()}.",
                    f"Thanks for sharing these {topic.lower()}. I've been looking for information on {category.lower()} for a while.",
                    f"This is exactly what I needed to read today. The {adjective.lower()} tips are very helpful.",
                    "I've been following your blog for some time now, and this is one of your best posts. Keep up the good work!",
                    f"I disagree with some points, but overall a good read for anyone interested in {category.lower()}.",
                ]

                comment_content = random.choice(comment_templates)

                # Create the comment
                comment = BlogComment.objects.create(
                    post=post,
                    author_name=comment_author,
                    content=comment_content,
                    is_approved=True,
                )

                self.stdout.write(
                    self.style.SUCCESS(f"Created comment by {comment.author_name}")
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {post_count} blog posts with {post_count * comment_count} comments"
            )
        )
