from __future__ import annotations

from django.db import models


class Profile(models.Model):
    bio = models.TextField()


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    profile = models.ForeignKey(Profile, null=True, on_delete=models.SET_NULL)


class Tag(models.Model):
    name = models.CharField(max_length=50)


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)


def defer_valid_fields() -> None:
    # Simple fields
    Article.objects.defer("id")
    Article.objects.defer("title")
    Article.objects.defer("content")
    Article.objects.defer("published")

    # Multiple fields in one call
    Article.objects.defer("title", "content")

    # FK field (by name and attname)
    Article.objects.defer("author")
    Article.objects.defer("author_id")

    # FK traversal
    Article.objects.defer("author__name")
    Article.objects.defer("author__email")

    # M2M (silently ignored by Django)
    Article.objects.defer("tags")

    # Clear deferrals
    Article.objects.defer(None)

    # Non-literal strings (skipped by validation)
    field: str = "foo"
    Article.objects.defer(field)

    # Chained defer() calls are additive — each is valid
    Article.objects.defer("title").defer("content")
    Article.objects.defer("content").filter(published=True).defer("title")

    # Re-deferring an already-deferred field is harmless
    Article.objects.defer("title").defer("title")

    # defer(None) clears all accumulated deferrals
    Article.objects.defer("title").defer("content").defer(None)

    # Valid double-underscore traversal alongside select_related()
    Article.objects.select_related().defer("author__name")
    Article.objects.select_related("author").defer("author__email")
    Article.objects.select_related("author").defer("author__name", "author__email")

    # Multi-level FK traversal with select_related
    Article.objects.select_related("author__profile").defer("author__profile__bio")

    # only() followed by defer() to exclude one of the loaded fields
    Article.objects.only("title", "content").defer("content")

    # defer() followed by only()
    Article.objects.defer("content").only("title")
