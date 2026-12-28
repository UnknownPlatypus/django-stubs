from __future__ import annotations

from typing import ClassVar, Self, assert_type

from django.db import models
from typing_extensions import TypeVar

T = TypeVar("T", bound="MyModel")


class MyManager(models.Manager[T]):
    pass


class MySubManager(MyManager):  # pyright: ignore[reportMissingTypeArgument]
    pass


class MyModel(models.Model):
    pass


class MySubModel(MyModel):
    objects: ClassVar[MySubManager[Self]] = MySubManager()  # pyright: ignore[reportInvalidTypeArguments]  # ty: ignore[invalid-type-form]


def subclass_manager_without_type_parameters() -> None:
    assert_type(MySubModel.objects, MySubManager[MySubModel])  # pyright: ignore[reportInvalidTypeArguments]  # ty: ignore[type-assertion-failure]
    assert_type(MySubModel.objects.get(), MySubModel)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
