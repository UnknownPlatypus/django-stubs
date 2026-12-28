from __future__ import annotations

from django.db import models


class Author(models.Model):
    created = models.DateTimeField(auto_now_add=True)


class Article(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)


def order_by_with_field_transforms() -> None:
    Article.objects.order_by("created__year", "created__month")
    Article.objects.order_by("-created__year")
    Article.objects.order_by("author__created__year")
    Article.objects.values("created__month", "created__year").order_by("created__year")


class Item(models.Model):
    data = models.JSONField()


def order_by_with_jsonfield_key_transforms() -> None:
    Item.objects.order_by("data__field")
    Item.objects.order_by("-data__field")
    Item.objects.order_by("data__nested__key")
