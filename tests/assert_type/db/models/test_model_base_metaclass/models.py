from __future__ import annotations

from abc import ABCMeta, abstractmethod
from typing import Generic, assert_type

from django.db import models
from django.db.models.base import ModelBase
from typing_extensions import TypeVar


class MyBase(ModelBase): ...


class MyModel(models.Model, metaclass=MyBase): ...


class Other(MyModel): ...


class This(MyModel):
    field = models.ForeignKey(Other, on_delete=models.CASCADE)


def test_custom_model_base_metaclass() -> None:
    this = This(field=Other())
    assert_type(this.field, Other)


T = TypeVar("T", bound="Something")


class AbstractModelMeta(ABCMeta, ModelBase): ...


class SomeClass(models.Model, Generic[T], metaclass=AbstractModelMeta):
    @abstractmethod
    def send_something(self) -> None: ...

    def get_attachment(self) -> T:
        raise NotImplementedError


class Something(models.Model): ...


def test_generic_model_with_old_style_type_variable_bound_to_forward_reference() -> None:
    def check(obj: SomeClass[Something]) -> None:  # pyright: ignore[reportUnusedFunction]
        assert_type(obj.get_attachment(), Something)
