from __future__ import annotations

from typing import assert_type

from django.db import models


class MyModel(models.Model):
    class MyManager(models.Manager):  # pyright: ignore[reportMissingTypeArgument]
        def get_instance(self) -> int:
            raise NotImplementedError

    objects = MyManager()


def nested_manager_class_definition() -> None:
    assert_type(MyModel.objects, MyModel.MyManager[MyModel, models.QuerySet[MyModel, MyModel]])  # pyright: ignore[reportInvalidTypeArguments]
    assert_type(MyModel.objects.get(), MyModel)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
