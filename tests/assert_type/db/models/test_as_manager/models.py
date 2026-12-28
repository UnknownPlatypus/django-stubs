from __future__ import annotations

from collections.abc import Sequence
from typing import assert_type

from django.db import models


class ModelQuerySet(models.QuerySet["MyModel"]):
    def custom_queryset_method(self) -> ModelQuerySet:
        return self.all()

    def returns_int_sequence(self) -> Sequence[int]:
        return [1]


class MyModel(models.Model):
    objects = ModelQuerySet.as_manager()


def includes_custom_queryset_methods() -> None:
    assert_type(MyModel.objects.custom_queryset_method(), ModelQuerySet[MyModel, MyModel])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportInvalidTypeArguments, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.all().custom_queryset_method(), ModelQuerySet[MyModel, MyModel])  # pyright: ignore[reportInvalidTypeArguments]
    assert_type(MyModel.objects.returns_int_sequence(), Sequence[int])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]


class ModelQuerySet1(models.QuerySet["MyModel1"]):
    def custom_queryset_method(self) -> ModelQuerySet1:
        return self.all()

    def returns_thing(self) -> int:
        return 1


class ModelQuerySet2(models.QuerySet["MyModel2"]):
    def custom_queryset_method(self) -> ModelQuerySet2:
        return self.all()

    def returns_thing(self) -> str:
        return "asdf"


class MyModel1(models.Model):
    objects = ModelQuerySet1.as_manager()


class MyModel2(models.Model):
    objects = ModelQuerySet2.as_manager()


def includes_custom_queryset_methods_on_unions() -> None:
    kls: type[MyModel1 | MyModel2] = MyModel1
    assert_type(
        kls.objects.custom_queryset_method(),  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
        ModelQuerySet1[MyModel1, MyModel1] | ModelQuerySet2[MyModel2, MyModel2],  # pyright: ignore[reportInvalidTypeArguments]  # ty: ignore[invalid-type-form]
    )
    assert_type(  # ty: ignore[type-assertion-failure]
        kls.objects.all().custom_queryset_method(),  # pyright: ignore[reportAssertTypeFailure]
        ModelQuerySet1[MyModel1, MyModel1] | ModelQuerySet2[MyModel2, MyModel2],  # pyright: ignore[reportInvalidTypeArguments]  # ty: ignore[invalid-type-form]
    )
    assert_type(kls.objects.returns_thing(), int | str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(kls.objects.get(), MyModel1 | MyModel2)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
