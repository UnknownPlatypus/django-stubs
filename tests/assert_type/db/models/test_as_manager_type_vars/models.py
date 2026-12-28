from __future__ import annotations

from typing import Generic, Self, assert_type

from django.db import models
from typing_extensions import TypeVar
from typing_extensions import override as typing_override

T = TypeVar("T", bound=models.Model)
T_2 = TypeVar("T_2", bound=models.Model)


class SomeMixin:
    def example_mixin(self, a: T) -> T:
        raise NotImplementedError


class OtherMixin(models.QuerySet[T]):
    def example_other_mixin(self) -> T:
        raise NotImplementedError

    def example_union(self) -> T | list[T]:
        raise NotImplementedError


class _MyModelQuerySet(OtherMixin[T], models.QuerySet[T], Generic[T]):
    def example(self) -> T:
        raise NotImplementedError

    def override(self) -> T:
        raise NotImplementedError

    def override2(self) -> T:
        raise NotImplementedError

    def dummy_override(self) -> int:
        raise NotImplementedError

    def test_sub_self(self) -> Self:
        raise NotImplementedError


class _MyModelQuerySet2(SomeMixin, _MyModelQuerySet[T_2]):
    def example_2(self) -> T_2:
        raise NotImplementedError

    @typing_override
    def override(self) -> T_2:
        raise NotImplementedError

    @typing_override
    def override2(self) -> T_2:
        raise NotImplementedError

    @typing_override
    def dummy_override(self) -> T_2:  # type: ignore[override]  # pyright: ignore[reportIncompatibleMethodOverride]  # pyrefly: ignore[bad-override]  # ty: ignore[incompatible-method-override]
        raise NotImplementedError

    def test_self(self) -> Self:
        raise NotImplementedError


class MyModelQuerySet(_MyModelQuerySet2["MyModel"]):
    @typing_override
    def override(self) -> MyModel:
        raise NotImplementedError


class MyModel(models.Model):
    objects = MyModelQuerySet.as_manager()


class MyOtherModel(models.Model):
    objects = _MyModelQuerySet2.as_manager()  # pyright: ignore[reportUnknownVariableType]


def handles_type_var_in_subclasses_of_subclasses_of_queryset() -> None:
    assert_type(MyModel.objects.example_2(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.example(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.example_2(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.override(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.override2(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.dummy_override(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.example_mixin(MyModel()), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.example_other_mixin(), MyModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyModel.objects.example_union(), MyModel | list[MyModel])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.example(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.example_2(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.override(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.override2(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.dummy_override(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.example_mixin(MyOtherModel()), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.example_other_mixin(), MyOtherModel)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.test_self(), _MyModelQuerySet2[MyOtherModel])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.test_sub_self(), _MyModelQuerySet2[MyOtherModel])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(MyOtherModel.objects.example_union(), MyOtherModel | list[MyOtherModel])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
