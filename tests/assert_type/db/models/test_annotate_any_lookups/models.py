from __future__ import annotations

from typing import Any, TypedDict, assert_type

from django.db import models
from django.db.models import QuerySet

from django_stubs_ext import WithAnnotations


class Blog(models.Model):
    pass


def test_annotate_allows_any_lookups_in_filter() -> None:
    class BlogAnnotations(TypedDict):
        distance: Any

    qs = Blog.objects.annotate(distance=models.Value(0))
    assert_type(qs, QuerySet[WithAnnotations[Blog, BlogAnnotations], WithAnnotations[Blog, BlogAnnotations]])
    assert_type(
        qs.filter(distance=10),
        QuerySet[WithAnnotations[Blog, BlogAnnotations], WithAnnotations[Blog, BlogAnnotations]],
    )
    assert_type(
        qs.filter(distance__lt=10),
        QuerySet[WithAnnotations[Blog, BlogAnnotations], WithAnnotations[Blog, BlogAnnotations]],
    )
    qs.filter(distance__lt__lt=10)
    qs.filter(distance__unknown_lookup=10)
