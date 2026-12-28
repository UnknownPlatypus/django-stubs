from __future__ import annotations

from typing import assert_type

from django.db import models


class MyQuerySet(models.QuerySet): ...  # pyright: ignore[reportMissingTypeArgument]


MyManager = models.Manager.from_queryset(MyQuerySet)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]


class Blog(models.Model):
    created_at = models.DateTimeField()

    objects = MyManager()  # pyright: ignore[reportUnknownVariableType]


def custom_untyped_queryset_is_parametrized_with_the_model() -> None:
    qs = Blog.objects.all()  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    assert_type(qs, MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs.get(id=1), Blog)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs[:9], MyQuerySet[Blog, Blog])  # pyright: ignore[reportAssertTypeFailure, reportInvalidTypeArguments]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
