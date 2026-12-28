from __future__ import annotations

from typing import Any, TypedDict, assert_type

from django.db import models
from django.db.models import Value

from django_stubs_ext import WithAnnotations


class Accommodation(models.Model):
    is_on_shelf = models.BooleanField()


class SomeQuerySet(models.QuerySet["Accommodation"]):
    pass


# Regression test from https://github.com/typeddjango/django-stubs/issues/1049
def custom_queryset_with_annotations_issue_1049() -> None:
    class AccommodationAnnotations(TypedDict):
        hello: Any
        hi: Any

    queryset = SomeQuerySet().annotate(hello=Value(True)).filter(is_on_shelf=True).annotate(hi=Value(False))
    assert_type(
        queryset,
        SomeQuerySet[
            WithAnnotations[Accommodation, AccommodationAnnotations],  # pyright: ignore[reportInvalidTypeArguments]
            WithAnnotations[Accommodation, AccommodationAnnotations],
        ],
    )
    assert_type(queryset.first(), WithAnnotations[Accommodation, AccommodationAnnotations] | None)
    assert_type(queryset.get(pk=1), WithAnnotations[Accommodation, AccommodationAnnotations])
    assert_type(queryset[0], WithAnnotations[Accommodation, AccommodationAnnotations])
