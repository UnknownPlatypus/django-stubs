from __future__ import annotations

from typing import Any, assert_type

from django.contrib.sites.managers import CurrentSiteManager
from django.contrib.sites.models import Site
from django.db import models


class MyManager(models.Manager):  # pyright: ignore[reportMissingTypeArgument]
    def get_instance(self) -> int:
        raise NotImplementedError

    def get_instance_untyped(self, name: str):  # type: ignore[no-untyped-def]  # pyright: ignore[reportUnknownParameterType]
        raise NotImplementedError


class User(models.Model):
    objects = MyManager()


class ChildUser(models.Model):
    objects = MyManager()


def custom_manager_returns_proper_model_types() -> None:
    assert_type(User.objects, MyManager[User, models.QuerySet[User, User]])  # pyright: ignore[reportInvalidTypeArguments]
    assert_type(User.objects.select_related(), models.QuerySet[User, User])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(User.objects.get(), User)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(User.objects.get_instance(), int)
    assert_type(User.objects.get_instance_untyped("hello"), Any)  # pyrefly: ignore[assert-type]

    assert_type(ChildUser.objects, MyManager[ChildUser, models.QuerySet[ChildUser, ChildUser]])  # pyright: ignore[reportInvalidTypeArguments]
    assert_type(ChildUser.objects.select_related(), models.QuerySet[ChildUser, ChildUser])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ChildUser.objects.get(), ChildUser)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ChildUser.objects.get_instance(), int)
    assert_type(ChildUser.objects.get_instance_untyped("hello"), Any)  # pyrefly: ignore[assert-type]


class MyModel(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
    on_site = CurrentSiteManager()  # pyright: ignore[reportUnknownVariableType]


def regression_manager_scope_foreign() -> None:
    assert_type(MyModel.on_site, CurrentSiteManager[MyModel])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
