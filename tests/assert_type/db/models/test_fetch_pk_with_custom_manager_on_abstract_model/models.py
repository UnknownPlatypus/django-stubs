from __future__ import annotations

from typing import Any, assert_type

from django.db import models


class BaseManager(models.Manager):  # pyright: ignore[reportMissingTypeArgument]
    pass


class BaseModel(models.Model):
    objects = BaseManager()

    class Meta:
        abstract = True

    def lock(self) -> None:
        assert_type(type(self).objects.values_list("pk"), models.QuerySet[BaseModel, tuple[Any]])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]


class MyModel(BaseModel):
    field = models.IntegerField()
