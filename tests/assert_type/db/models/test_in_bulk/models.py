from __future__ import annotations

from typing import Any, Final, Literal

from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    code = models.CharField(max_length=10)
    category = models.CharField(max_length=10)
    published = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["code"], name="unique_code"),
            models.UniqueConstraint(fields=["category", "title"], name="unique_category_title"),
        ]


def in_bulk_valid() -> None:
    # Default (no field_name — uses pk)
    Article.objects.in_bulk()

    # Explicit pk
    Article.objects.in_bulk(field_name="pk")

    # Unique field
    Article.objects.in_bulk(field_name="slug")

    # Field unique through a single-field UniqueConstraint
    Article.objects.in_bulk(field_name="code")

    # Non-literal field_name (skipped by validation)
    field: str = "title"
    Article.objects.in_bulk(field_name=field)

    # With id_list
    Article.objects.in_bulk([1, 2, 3])
    Article.objects.in_bulk([1, 2], field_name="pk")

    # Async variant with valid field
    async def test_async() -> None:  # pyright: ignore[reportUnusedFunction]
        await Article.objects.ain_bulk(field_name="slug")

    # Non-unique, but already distinct() on exactly this field - allowed at runtime.
    Article.objects.distinct("title").in_bulk(field_name="title")

    # A single Any-typed distinct() argument could be any field, including this one.
    distinct_field: Any = "title"
    Article.objects.distinct(distinct_field).in_bulk(field_name="title")

    # Final/Literal-typed arguments are still resolvable to a literal, same as a plain string.
    TITLE_FIELD: Final = "title"
    Article.objects.distinct(TITLE_FIELD).in_bulk(field_name="title")
    literal_field: Literal["title"] = "title"
    Article.objects.distinct(literal_field).in_bulk(field_name="title")
