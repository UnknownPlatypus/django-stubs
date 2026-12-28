from __future__ import annotations

from typing import ClassVar, assert_type

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import AbstractUser, UserManager
from django.db.models import QuerySet


class MyBaseUserManager(BaseUserManager["MyBaseUser"]): ...


class MyBaseUser(AbstractBaseUser):
    objects = MyBaseUserManager()


class MyUserManager(UserManager["MyUser"]): ...


class MyUser(AbstractUser):
    objects: ClassVar[MyUserManager] = MyUserManager()  # pyright: ignore[reportIncompatibleVariableOverride]  # pyrefly: ignore[bad-override]


def can_override_abstract_user_manager() -> None:
    assert_type(MyBaseUser.objects, MyBaseUserManager)
    assert_type(MyBaseUser.objects.all(), QuerySet[MyBaseUser, MyBaseUser])
    assert_type(MyUser.objects, MyUserManager)
    assert_type(MyUser.objects.all(), QuerySet[MyUser, MyUser])
