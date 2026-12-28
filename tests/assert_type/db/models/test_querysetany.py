from __future__ import annotations

from typing import Any, assert_type

from django.db.models.query import QuerySet

from django_stubs_ext import QuerySetAny


def queryset_isinstance_check() -> None:
    def foo(q: QuerySet[Any]) -> None:
        pass

    def bar(q: QuerySetAny) -> None:  # pyright: ignore[reportUnknownParameterType]
        pass

    def baz(obj: object) -> None:  # pyright: ignore[reportUnusedFunction]
        if isinstance(obj, QuerySetAny):
            assert_type(obj, QuerySet[Any, Any])
            foo(obj)  # pyright: ignore[reportUnknownArgumentType]
            bar(obj)

        if isinstance(obj, QuerySet):
            assert_type(obj, QuerySet[Any, Any])
            foo(obj)  # pyright: ignore[reportUnknownArgumentType]
            bar(obj)
