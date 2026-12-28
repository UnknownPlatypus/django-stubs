from __future__ import annotations

from typing import assert_type

from django.db import models


class User(models.Model):
    pass


def sync_for() -> None:
    for user in User.objects.all():
        assert_type(user, User)


def async_for() -> None:
    async def main() -> None:  # pyright: ignore[reportUnusedFunction]
        async for user in User.objects.all():
            assert_type(user, User)
