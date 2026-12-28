from __future__ import annotations

from typing import assert_type

from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.db.models.options import Options


class AuthUser(AbstractBaseUser, PermissionsMixin):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        abstract = False
        db_table = "auth_user"


def can_combine_permissions_mixin_and_abstract_base_user() -> None:
    assert_type(AuthUser._meta, Options[AuthUser])
    assert_type(AuthUser()._meta, Options[AuthUser])
    assert_type(PermissionsMixin._meta, Options[PermissionsMixin])
    assert_type(AbstractBaseUser._meta, Options[AbstractBaseUser])
