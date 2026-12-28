from __future__ import annotations

from typing import TYPE_CHECKING, TypedDict

from django.db import models

from django_stubs_ext import WithAnnotations

if TYPE_CHECKING:
    from uuid import UUID

    from django.db.models import QuerySet


class MyModel(models.Model):
    name = models.CharField(max_length=100)


class MyAnnotations(TypedDict):
    scan_id: UUID | None


AnnotatedModel = WithAnnotations[MyModel, MyAnnotations]


# Regression test for https://github.com/typeddjango/django-stubs/issues/3098
# __isnull lookup on annotated fields should expect bool, not the annotation type
def test_annotated_field_lookup_type_checking_ok() -> None:
    def filter_annotated(qs: QuerySet[AnnotatedModel]) -> QuerySet[AnnotatedModel]:  # pyright: ignore[reportUnusedFunction]
        # __isnull lookup should accept bool, not UUID
        return qs.filter(scan_id__isnull=True)
