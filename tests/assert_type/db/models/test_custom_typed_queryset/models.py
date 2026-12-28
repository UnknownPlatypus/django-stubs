from __future__ import annotations

from collections.abc import Iterator
from datetime import date, datetime
from typing import Any, assert_type

from django.db import models
from django.db.models.query import QuerySet, RawQuerySet
from django.utils import timezone


class MyQuerySet(models.QuerySet["Blog"]): ...


MyManager = models.Manager.from_queryset(MyQuerySet)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]


class Blog(models.Model):
    created_at = models.DateTimeField()

    objects = MyManager()  # pyright: ignore[reportUnknownVariableType]


def custom_typed_queryset_basic_methods_return_type() -> None:
    qs = Blog.objects.all()  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    assert_type(qs, MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.get(id=1), Blog)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(iter(qs), Iterator[Blog])  # pyright: ignore[reportAssertTypeFailure, reportUnknownArgumentType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.iterator(), Iterator[Blog])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.first(), Blog | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.earliest(), Blog)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs[0], Blog)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs[:9], MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.create(), Blog)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.get_or_create(), tuple[Blog, bool])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.exists(), bool)
    assert_type(qs.none(), MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.update_or_create(), tuple[Blog, bool])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.explain(), str)
    assert_type(qs.raw(qs.explain()), RawQuerySet[Blog])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    # .dates / .datetimes
    assert_type(Blog.objects.dates("created_at", "day"), QuerySet[Blog, date])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.datetimes("created_at", "day"), QuerySet[Blog, datetime])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]

    # AND-ing QuerySets
    assert_type(Blog.objects.all() & Blog.objects.all(), MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # bulk methods
    assert_type(qs.count(), int)
    assert_type(qs.update(created_at=timezone.now()), int)
    assert_type(qs.in_bulk(), dict[Any, Blog])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.bulk_update(list(qs), fields=["created_at"]), int)  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
    assert_type(qs.bulk_create([]), list[Blog])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.delete(), tuple[int, dict[str, int]])
