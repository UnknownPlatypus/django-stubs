from __future__ import annotations

from typing import Any, assert_type

from django.db import models
from django.db.models import BinaryField, CharField, IntegerField, OuterRef, Subquery
from django.db.models.functions import Left, Right, Substr


class User(models.Model):
    username = models.CharField(max_length=100)


def annotate_resolves_output_field_from_subquery_generic() -> None:
    # Subquery with explicit output_field=IntegerField() → int
    int_subquery = Subquery(User.objects.filter(pk=OuterRef("pk")).values("id")[:1], output_field=IntegerField())
    val_int = User.objects.annotate(val=int_subquery).get().val  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val_int, int)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Subquery with explicit output_field=CharField() → str
    char_subquery = Subquery(User.objects.filter(pk=OuterRef("pk")).values("username")[:1], output_field=CharField())
    val_str = User.objects.annotate(val=char_subquery).get().val  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val_str, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Subquery with nullable output_field → int | None
    nullable_sub = Subquery(
        User.objects.filter(pk=OuterRef("pk")).values("id")[:1], output_field=IntegerField(null=True)
    )
    val_nullable = User.objects.annotate(val=nullable_sub).get().val  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val_nullable, int | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Subquery without output_field → Any
    plain_subquery = Subquery(User.objects.filter(pk=OuterRef("pk")).values("id")[:1])
    val_any = User.objects.annotate(val=plain_subquery).get().val  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val_any, Any)


def annotate_resolves_output_field_from_func_generic() -> None:
    # Substr with explicit output_field=BinaryField() via variable
    sub = Substr("username", 1, 100, output_field=BinaryField())
    val = User.objects.annotate(preview=sub).get().preview  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val, bytes | memoryview[int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Substr with explicit output_field=BinaryField() inlined
    val2 = User.objects.annotate(preview=Substr("username", 1, 100, output_field=BinaryField())).get().preview  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(val2, bytes | memoryview[int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Left with explicit output_field=BinaryField()
    left_expr = Left("username", 5, output_field=BinaryField())
    left_val = User.objects.annotate(prefix=left_expr).get().prefix  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(left_val, bytes | memoryview[int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Right with explicit output_field=BinaryField()
    right_expr = Right("username", 5, output_field=BinaryField())
    right_val = User.objects.annotate(suffix=right_expr).get().suffix  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(right_val, bytes | memoryview[int])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
