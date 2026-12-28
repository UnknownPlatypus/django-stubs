from __future__ import annotations

from typing import assert_type

from django.db import models
from typing_extensions import TypeVar


class User(models.Model):
    pass


def test_every_model_has_objects_queryset_available() -> None:
    assert_type(User.objects, models.Manager[User, models.QuerySet[User, User]])
    assert_type(User.objects.get(), User)


class Parent(models.Model):
    pass


class Child(Parent):
    pass


def every_model_has_its_own_objects_queryset() -> None:
    assert_type(Parent.objects, models.Manager[Parent, models.QuerySet[Parent, Parent]])
    assert_type(Child.objects, models.Manager[Child, models.QuerySet[Child, Child]])


_T = TypeVar("_T", bound=models.Model)


class CustomManager(models.Manager[_T]):
    pass


class MyModel(models.Model):
    manager = CustomManager["MyModel"]()  # pyrefly: ignore[not-a-type]


def if_custom_manager_defined_it_is_set_to_default_manager() -> None:
    assert_type(MyModel._default_manager, CustomManager[MyModel])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]


class UserManager(models.Manager["MyUser"]):
    def get_or_404(self) -> MyUser:
        raise NotImplementedError


class MyUser(models.Model):
    objects = UserManager()


def test_leave_as_is_if_objects_is_set_and_fill_typevars_with_outer_class() -> None:
    assert_type(MyUser.objects, UserManager)
    assert_type(MyUser.objects.get(), MyUser)
    assert_type(MyUser.objects.get_or_404(), MyUser)
