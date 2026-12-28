from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models import F


class BookQuerySet(models.QuerySet["Book"]):
    pass


class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)

    objects = models.Manager.from_queryset(BookQuerySet)()  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]


def leak() -> None:
    Book.objects.annotate(dupe_author=F("name"))  # pyright: ignore[reportUnknownMemberType]


def consume() -> Book | None:
    book: Book | None = None
    if True:
        book = Book.objects.filter(name="foo").first()  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        assert_type(book, Book | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    if not book:
        book = Book(name="foo", author="bar")
    return book  # pyright: ignore[reportUnknownVariableType]


def annotate_does_not_leak_across_functions() -> None:
    assert_type(consume(), Book | None)
