from __future__ import annotations

from django.db import models
from django.db.models import F
from django.db.models.functions import Lower


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="article")


def distinct_valid_fields() -> None:
    # Bare distinct (no field names)
    Article.objects.distinct()

    # Simple fields
    Article.objects.distinct("title")
    Article.objects.distinct("pk")
    Article.objects.distinct("id")

    # FK traversal
    Article.objects.distinct("author__name")

    # Multiple fields
    Article.objects.distinct("title", "author__name")

    # FK id field
    Article.objects.distinct("author_id")

    # Transform
    Article.objects.distinct("created__date")

    # Annotated fields
    Article.objects.annotate(foo=F("id")).distinct("foo")

    # Fields selected via values()/values_list(), including aliases
    Article.objects.values("title").distinct("title")
    Article.objects.values(lower_title=Lower("title")).distinct("lower_title")

    # Non-literal strings (skipped by validation)
    field: str = "foo"
    Article.objects.distinct(field)

    # Reverse FK traversal
    Author.objects.distinct("article__title")

    # Chained
    Article.objects.filter(published=True).distinct("title")
