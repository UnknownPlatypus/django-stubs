from __future__ import annotations

from django.db import models
from django.db.models import F, OrderBy


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="article")


def order_by_valid_fields() -> None:
    # Simple fields
    Article.objects.order_by("title")
    Article.objects.order_by("pk")
    Article.objects.order_by("id")

    # Descending
    Article.objects.order_by("-title")
    Article.objects.order_by("-pk")

    # Random ordering
    Article.objects.order_by("?")

    # FK traversal
    Article.objects.order_by("author__name")
    Article.objects.order_by("-author__name")

    # Multiple fields
    Article.objects.order_by("title", "-author__name")

    # Annotated fields
    Article.objects.annotate(foo=F("id")).order_by("foo")

    # Non-literal strings (skipped by validation)
    field: str = "title"
    Article.objects.order_by(field)

    # F expressions and OrderBy objects (not string literals, skipped)
    Article.objects.order_by(F("title"))
    Article.objects.order_by(OrderBy(F("title")))

    # earliest / latest
    Article.objects.earliest("title")
    Article.objects.latest("title")
    Article.objects.earliest("author__name")
    Article.objects.latest("-title")

    # FK id field
    Article.objects.order_by("author_id")

    # Clear ordering with no arguments
    Article.objects.order_by()

    # Chained order_by calls (second overrides first)
    Article.objects.order_by("title").order_by("-author__name")

    # Reverse FK traversal (Author -> Article)
    Author.objects.order_by("article__title")
    Author.objects.order_by("-article__title")

    # values() / values_list() then order_by
    Article.objects.values("title").order_by("title")
    Article.objects.values_list("title", flat=True).order_by("title")

    # values() with annotation then order_by
    Article.objects.values(name=F("author__name")).order_by("name")

    # values() alias preserved through a subsequent annotate()
    Article.objects.values(name=F("id")).annotate(foo=F("id")).order_by("name")
    Article.objects.values(name=F("id")).annotate(foo=F("id")).order_by("foo")
