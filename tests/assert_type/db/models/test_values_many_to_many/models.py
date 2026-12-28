from __future__ import annotations

from typing import TypedDict, assert_type

from django.db import models
from django.db.models.query import QuerySet


class Author(models.Model):
    pass


class Book(models.Model):
    authors = models.ManyToManyField(Author, related_name="books")


def values_of_many_to_many_field() -> None:
    class AuthorsRow(TypedDict):
        authors: int

    class BooksRow(TypedDict):
        books: int

    assert_type(Book.objects.values("authors"), QuerySet[Book, AuthorsRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Author.objects.values("books"), QuerySet[Author, BooksRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
