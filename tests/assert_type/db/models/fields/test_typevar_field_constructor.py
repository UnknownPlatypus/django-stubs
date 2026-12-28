from __future__ import annotations

from typing import Any, assert_type

from django.db.models import CharField, Field
from typing_extensions import TypeVar

F = TypeVar("F", bound=Field)


# Regression test for #3780: a `Field` subclass can be called through a type variable,
# e.g. `type[F]` where `F` is bound to `Field`. The return type of that call is the type
# variable itself, not an `Instance`; the plugin used to assert it was an `Instance` and
# crashed mypy with an INTERNAL ERROR.
def field_class_called_through_typevar_does_not_crash() -> None:
    def labeled_field(field_class: type[F], *args: Any, label: str, **kwargs: Any) -> F:
        field = field_class(*args, **kwargs)
        assert_type(field, F)
        return field

    assert_type(labeled_field(CharField, max_length=10, label="name"), CharField[Any, Any])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
