from __future__ import annotations

from django.db import models
from django.db.models import Count, Exists, OuterRef


class Blog(models.Model):
    name = models.CharField(max_length=100)


class Entry(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)


def aggregate_filter_accepts_exists_expression() -> None:
    Blog.objects.aggregate(
        entry_count=Count("id", filter=Exists(Entry.objects.filter(blog_id=OuterRef("id")))),
    )
