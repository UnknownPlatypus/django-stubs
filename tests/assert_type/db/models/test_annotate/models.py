from __future__ import annotations

from typing import TYPE_CHECKING, Any, TypedDict, assert_type

from django.db import models
from django.db.models import Count, F, QuerySet

from django_stubs_ext import WithAnnotations

if TYPE_CHECKING:
    from collections.abc import Iterable


class User(models.Model):
    username = models.CharField(max_length=100)


def annotate_positional_aggregate_uses_default_alias() -> None:
    # Positional Aggregate gets Django's default_alias: <field>__<name_lower>.
    user = User.objects.annotate(Count("id")).get()
    assert_type(user.id__count, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]

    # Multiple positional aggregates produce multiple default aliases.
    multi = User.objects.annotate(Count("id"), Count("username")).get()
    assert_type(multi.id__count, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(multi.username__count, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]


def annotate_twice_works() -> None:
    class UserAnnotations(TypedDict):
        foo: Any
        bar: Any

    # Django annotations are additive
    qs = User.objects.annotate(foo=F("id"))
    qs = qs.annotate(bar=F("id"))
    annotated = qs.get()
    assert_type(annotated, WithAnnotations[User, UserAnnotations])
    assert_type(annotated.foo, Any)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    assert_type(annotated.bar, Any)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    assert_type(annotated.username, str)


class Blog(models.Model):
    text = models.CharField(max_length=100)


def annotate_then_values_list_flat_slice_preserves_row_type() -> None:
    class BlogAnnotations(TypedDict):
        a: Any

    class Row(TypedDict):
        id: int

    qs = Blog.objects.annotate(a=F("id")).values_list("id", flat=True)
    assert_type(qs, QuerySet[WithAnnotations[Blog, BlogAnnotations], int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(qs[:], QuerySet[WithAnnotations[Blog, BlogAnnotations], int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    def get_blog_ids() -> Iterable[int]:  # pyright: ignore[reportUnusedFunction]
        return Blog.objects.annotate(a=F("id")).values_list("id", flat=True)[:]

    # Also preserve non-flat tuple row types and TypedDict row types from values().
    assert_type(  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
        Blog.objects.annotate(a=F("id")).values_list("id", "text")[:],  # pyright: ignore[reportAssertTypeFailure]
        QuerySet[WithAnnotations[Blog, BlogAnnotations], tuple[int, str]],
    )
    assert_type(Blog.objects.annotate(a=F("id")).values("id")[:], QuerySet[WithAnnotations[Blog, BlogAnnotations], Row])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
