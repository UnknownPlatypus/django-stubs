from __future__ import annotations

from typing import TypedDict, assert_type

from django.db import models


class Kind(models.TextChoices):
    NEWS = "news"


class Blog(models.Model):
    kind: Kind = models.CharField(max_length=10, choices=Kind.choices)  # type: ignore[assignment]  # pyright: ignore[reportAssignmentType]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]


def values_list_honors_annotated_field_type() -> None:
    class Row(TypedDict):
        kind: Kind

    assert_type(Blog.objects.values_list("kind", flat=True).get(), Kind)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Blog.objects.values("kind").get(), Row)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
