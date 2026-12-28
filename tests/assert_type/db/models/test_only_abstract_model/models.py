from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models import QuerySet


class AbstractArticle(models.Model):
    title = models.CharField(max_length=200)

    class Meta:
        abstract = True


class Article(AbstractArticle):
    pass


def only_pk_on_abstract_model_no_crash() -> None:
    def test(qs: QuerySet[AbstractArticle]) -> None:  # pyright: ignore[reportUnusedFunction]
        assert_type(qs.only("pk"), QuerySet[AbstractArticle, AbstractArticle])
