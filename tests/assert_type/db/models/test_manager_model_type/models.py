from __future__ import annotations

from typing import ClassVar, assert_type

from django.db import models
from django.db.models import Manager, QuerySet


class UnrelatedModel(models.Model):
    objects = models.Manager["UnrelatedModel"]()  # pyrefly: ignore[not-a-type]


class MyModel(models.Model):
    pass


def model_has_a_manager_of_the_same_type() -> None:
    assert_type(UnrelatedModel.objects, Manager[UnrelatedModel, QuerySet[UnrelatedModel, UnrelatedModel]])  # pyrefly: ignore[assert-type]
    assert_type(UnrelatedModel.objects.first(), UnrelatedModel | None)  # pyrefly: ignore[assert-type]

    assert_type(MyModel.objects, Manager[MyModel, QuerySet[MyModel, MyModel]])
    assert_type(MyModel.objects.first(), MyModel | None)


class UnrelatedModel2(models.Model):
    objects = models.Manager()  # pyright: ignore[reportUnknownVariableType]


class MyModel2(models.Model):
    pass


def manager_without_annotation_of_the_model_gets_it_from_outer_one() -> None:
    assert_type(UnrelatedModel2.objects, Manager[UnrelatedModel2, QuerySet[UnrelatedModel2, UnrelatedModel2]])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(UnrelatedModel2.objects.first(), UnrelatedModel2 | None)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    assert_type(MyModel2.objects, Manager[MyModel2, QuerySet[MyModel2, MyModel2]])
    assert_type(MyModel2.objects.first(), MyModel2 | None)


class ParentOfMyModel3(models.Model):
    objects = models.Manager()  # pyright: ignore[reportUnknownVariableType]


class MyModel3(ParentOfMyModel3):
    pass


def inherited_manager_has_the_proper_type_of_model() -> None:
    assert_type(ParentOfMyModel3.objects, Manager[ParentOfMyModel3, QuerySet[ParentOfMyModel3, ParentOfMyModel3]])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ParentOfMyModel3.objects.first(), ParentOfMyModel3 | None)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    assert_type(MyModel3.objects, Manager[MyModel3, QuerySet[MyModel3, MyModel3]])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(MyModel3.objects.first(), MyModel3 | None)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]


class ParentOfMyModel4(models.Model):
    objects = models.Manager()  # pyright: ignore[reportUnknownVariableType]


class MyModel4(ParentOfMyModel4):
    objects: ClassVar[models.Manager[MyModel4]] = models.Manager["MyModel4"]()  # pyrefly: ignore[not-a-type]


def inheritance_with_explicit_type_on_child_manager() -> None:
    assert_type(ParentOfMyModel4.objects, Manager[ParentOfMyModel4, QuerySet[ParentOfMyModel4, ParentOfMyModel4]])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ParentOfMyModel4.objects.first(), ParentOfMyModel4 | None)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    assert_type(MyModel4.objects, Manager[MyModel4, QuerySet[MyModel4, MyModel4]])
    assert_type(MyModel4.objects.first(), MyModel4 | None)
