from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models import Prefetch
from django.db.models.query import RawQuerySet


class Person(models.Model): ...


class Book(models.Model):
    author = models.ForeignKey(Person, on_delete=models.CASCADE)


def raw_queryset_prefetch_related_signatures() -> None:
    raw_qs = Book.objects.raw("SELECT 1")
    assert_type(raw_qs.prefetch_related(), RawQuerySet[Book])
    assert_type(raw_qs.prefetch_related(None), RawQuerySet[Book])
    assert_type(raw_qs.prefetch_related("author"), RawQuerySet[Book])
    assert_type(raw_qs.prefetch_related(Prefetch("author")), RawQuerySet[Book])
