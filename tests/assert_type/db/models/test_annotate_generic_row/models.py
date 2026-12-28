from __future__ import annotations

from typing import TypedDict, assert_type

from django.db import models
from django.db.models import F
from typing_extensions import TypeVar

from django_stubs_ext import WithAnnotations


class AnnWithFoo(TypedDict):
    foo: str


M = TypeVar("M", bound=models.Model)
R = TypeVar("R", bound=models.Model)


class TagQuerySet(models.QuerySet[M, R]):
    def annotate_with_foo(self) -> TagQuerySet[WithAnnotations[M, AnnWithFoo], WithAnnotations[R, AnnWithFoo]]:
        return self.annotate(foo=F("id"))


class Tag(models.Model):
    name = models.CharField(max_length=10)
    objects = TagQuerySet.as_manager()  # pyright: ignore[reportUnknownVariableType]


# Regression test from https://github.com/typeddjango/django-stubs/pull/3068
def annotate_in_generic_queryset_with_distinct_row_type_var() -> None:
    assert_type(  # ty: ignore[type-assertion-failure]
        Tag.objects.annotate_with_foo(),  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
        TagQuerySet[WithAnnotations[Tag, AnnWithFoo], WithAnnotations[Tag, AnnWithFoo]],
    )
    assert_type(Tag.objects.annotate_with_foo().get().foo, str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
