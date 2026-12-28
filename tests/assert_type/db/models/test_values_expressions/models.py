from __future__ import annotations

from typing import Any, TypedDict, assert_type

from django.db import models
from django.db.models import F
from django.db.models.functions import Lower
from django.db.models.query import QuerySet


class Blog(models.Model):
    num_posts = models.IntegerField()
    text = models.CharField(max_length=100)


def queryset_values_with_expressions() -> None:
    class IdRow(TypedDict):
        id: int

    class Row(TypedDict):
        id: int
        num_posts: int
        text: str

    class FooRow(TypedDict):
        foo: Any

    class IdFooRow(TypedDict):
        id: int
        foo: Any

    class LowerTextRow(TypedDict):
        id: int
        lower_text: Any

    assert_type(Blog.objects.values("id"), QuerySet[Blog, IdRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.values("id", "num_posts", "text"), QuerySet[Blog, Row])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.values(foo=F("id")), QuerySet[Blog, FooRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.values("id", foo=F("id")), QuerySet[Blog, IdFooRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.values("id", lower_text=Lower("text")), QuerySet[Blog, LowerTextRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]


class Author(models.Model):
    name = models.CharField(max_length=100)


class Book(models.Model):
    authors = models.ManyToManyField(Author, related_name="books")


class PremiumBookDetails(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)


def queryset_values_m2m_fk_with_expressions() -> None:
    class PremiumPriceRow(TypedDict):
        premium_price: Any

    class TeamNameRow(TypedDict):
        team_name: Any

    assert_type(Book.objects.values(premium_price=F("premiumbookdetails__price")), QuerySet[Book, PremiumPriceRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Book.objects.values(team_name=F("authors__name")), QuerySet[Book, TeamNameRow])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
