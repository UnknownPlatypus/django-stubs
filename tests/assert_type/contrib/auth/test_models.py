from __future__ import annotations

from typing import assert_type

from django.contrib.auth.models import AbstractBaseUser, Group, Permission, User, UserManager
from django.db.models import QuerySet


class MyUser(AbstractBaseUser):
    pass


class Manager(UserManager[MyUser]):
    pass


assert_type(Manager().create_user("username"), MyUser)

assert_type(User.objects, UserManager[User])
assert_type(User.objects.create_superuser("admin"), User)

assert_type(Permission().group_set.all(), QuerySet[Group])
