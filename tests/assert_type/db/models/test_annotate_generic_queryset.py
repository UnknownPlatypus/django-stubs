from __future__ import annotations

from typing import Any, assert_type

from django.db import models
from typing_extensions import TypeVar

_Model = TypeVar("_Model", bound=models.Model)


def values_then_annotate_on_generic_queryset_typevar() -> None:
    def latest_max(qs: models.QuerySet[_Model]) -> dict[str, Any] | None:  # pyright: ignore[reportUnusedFunction]
        annotated = qs.values("id").annotate(foo=models.Max("id"))
        assert_type(annotated, models.QuerySet[models.Model, dict[str, Any]])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
        return annotated.first()
