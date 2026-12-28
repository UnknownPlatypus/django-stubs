from __future__ import annotations

from typing import Any, TypedDict, assert_type

from django.db import models


class Blog(models.Model):
    data = models.JSONField(default=dict)
    text = models.CharField(max_length=100, default="")
    num_posts = models.IntegerField(default=0)


def queryset_values_field_with_default_is_not_nullable() -> None:
    class Row(TypedDict):
        data: Any
        text: str
        num_posts: int

    values = Blog.objects.values("data", "text", "num_posts").get()
    assert_type(values, Row)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    values["data"].get("key")
