from __future__ import annotations

from typing import assert_type

from django.db import models
from typing_extensions import TypeVar

from django_stubs_ext.db.models import TypedModelMeta

_T = TypeVar("_T", bound=models.Model)


class Manager1(models.Manager[_T]):
    pass


class Manager2(models.Manager[_T]):
    pass


class MyModel(models.Model):
    class Meta(TypedModelMeta):
        default_manager_name = "m2"

    m1 = Manager1["MyModel"]()  # pyrefly: ignore[not-a-type]
    m2 = Manager2["MyModel"]()  # pyrefly: ignore[not-a-type]


def if_default_manager_name_is_passed_set_default_manager_to_it() -> None:
    assert_type(MyModel._default_manager, Manager2[MyModel])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
