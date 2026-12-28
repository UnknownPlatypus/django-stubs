from __future__ import annotations

from typing import Generic, assert_type

from django.db import models
from typing_extensions import TypeVar

T1 = TypeVar("T1", bound="AbstractBase1")


class CustomManager1(models.Manager[T1], Generic[T1]): ...


class AbstractBase1(models.Model):
    name = models.CharField(max_length=50)
    manager1 = CustomManager1()  # pyright: ignore[reportUnknownVariableType]

    class Meta:
        abstract = True


T2 = TypeVar("T2", bound="AbstractBase2")


class CustomManager2(models.Manager[T2], Generic[T2]): ...


class AbstractBase2(models.Model):
    value = models.CharField(max_length=50)
    restricted = CustomManager2()  # pyright: ignore[reportUnknownVariableType]

    class Meta:
        abstract = True


class Child(AbstractBase1, AbstractBase2): ...  # pyright: ignore[reportIncompatibleVariableOverride]


def managers_inherited_from_abstract_classes_multiple_inheritance_with_generic() -> None:
    assert_type(Child.manager1, CustomManager1[Child])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Child.manager1.get(), Child)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Child.restricted, CustomManager2[Child])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Child.restricted.get(), Child)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(AbstractBase1.manager1, CustomManager1[AbstractBase1])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]
    assert_type(AbstractBase1.manager1.get(), AbstractBase1)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]
    assert_type(AbstractBase2.restricted, CustomManager2[AbstractBase2])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]
    assert_type(AbstractBase2.restricted.get(), AbstractBase2)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]
