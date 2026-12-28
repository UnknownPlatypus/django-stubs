from __future__ import annotations

from typing import TypedDict, assert_type

from django.db import models


class Blog(models.Model):
    num_posts = models.IntegerField()
    text = models.CharField(max_length=100, blank=True)


def queryset_values_blank_charfield() -> None:
    class Row(TypedDict):
        text: str

    values = Blog.objects.values("text").get()
    assert_type(values, Row)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(values["text"], str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
