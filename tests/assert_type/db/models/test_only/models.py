from __future__ import annotations

from django.db import models


class Profile(models.Model):
    bio = models.TextField()


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    profile = models.ForeignKey(Profile, null=True, on_delete=models.SET_NULL)


class Editor(models.Model):
    username = models.CharField(max_length=50)


class Tag(models.Model):
    name = models.CharField(max_length=50)


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    editor = models.ForeignKey(Editor, null=True, on_delete=models.SET_NULL)
    tags = models.ManyToManyField(Tag)


def only_valid_fields() -> None:
    # Simple fields
    Article.objects.only("pk")
    Article.objects.only("id")
    Article.objects.only("title")
    Article.objects.only("content")
    Article.objects.only("published")

    # Multiple fields
    Article.objects.only("title", "content")

    # FK field (by name and attname)
    Article.objects.only("author")
    Article.objects.only("author_id")

    # FK traversal
    Article.objects.only("author__name")
    Article.objects.only("author__email")

    # M2M
    Article.objects.only("tags")

    # Non-literal strings (skipped by validation)
    field: str = "foo"
    Article.objects.only(field)

    # Chained only() calls — each is independently valid
    Article.objects.only("title").only("content")
    Article.objects.only("title", "content").only("published")
    Article.objects.only("title").filter(published=True).only("content")

    # Valid double-underscore traversal with select_related
    Article.objects.select_related("author").only("title", "author__name")
    Article.objects.select_related("author").only("author__email")

    # Multi-level FK traversal with select_related
    Article.objects.select_related("author__profile").only("title", "author__profile__bio")

    # Two separate FK relations in one only() call
    Article.objects.only("author__name", "editor__username")
    Article.objects.only("title", "author__name", "editor__username")
