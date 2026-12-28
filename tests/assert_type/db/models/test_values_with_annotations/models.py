from __future__ import annotations

from typing import TYPE_CHECKING, TypedDict, assert_type

from django.db import models

from django_stubs_ext import WithAnnotations

if TYPE_CHECKING:
    from django.db.models import QuerySet


class MyModel(models.Model):
    name = models.CharField(max_length=100)


class MyAnnotations(TypedDict):
    extra_id: int | None


AnnotatedModel = WithAnnotations[MyModel, MyAnnotations]


def test_values_and_values_list_on_with_annotations_queryset() -> None:
    class Row(TypedDict):
        extra_id: int | None

    class NameRow(TypedDict):
        name: str

    class MixedRow(TypedDict):
        name: str
        extra_id: int | None

    class AllRow(TypedDict):
        id: int
        name: str
        extra_id: int | None

    def get_qs() -> QuerySet[AnnotatedModel]:
        raise NotImplementedError

    qs = get_qs()

    # .values() with annotation field should produce a TypedDict
    values_result = qs.values("extra_id").get()
    assert_type(values_result, Row)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values() with model field should still work
    model_field_values = qs.values("name").get()
    assert_type(model_field_values, NameRow)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values() with both model and annotation fields
    mixed_values = qs.values("name", "extra_id").get()
    assert_type(mixed_values, MixedRow)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values() with no params on annotated queryset includes model + annotation fields
    bare_values = qs.values().get()
    assert_type(bare_values, AllRow)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list() with annotation field should resolve its type
    vl_annotation = qs.values_list("extra_id").get()
    assert_type(vl_annotation, tuple[int | None])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list() with model field should still work
    vl_model = qs.values_list("name").get()
    assert_type(vl_model, tuple[str])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list() with both model and annotation fields
    vl_mixed = qs.values_list("name", "extra_id").get()
    assert_type(vl_mixed, tuple[str, int | None])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list(flat=True) with annotation field
    vl_flat = qs.values_list("extra_id", flat=True).get()
    assert_type(vl_flat, int | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list(named=True) with annotation field
    vl_named = qs.values_list("name", "extra_id", named=True).get()
    assert_type(vl_named.name, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(vl_named.extra_id, int | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # .values_list(named=True) with no params merges model + annotation fields
    vl_named_bare = qs.values_list(named=True).get()
    assert_type(vl_named_bare.name, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(vl_named_bare.extra_id, int | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Annotations declared on the row only are resolved too
    def get_row_only_qs() -> QuerySet[MyModel, AnnotatedModel]:
        raise NotImplementedError

    get_row_only_qs().filter(extra_id=1)
    assert_type(get_row_only_qs().values_list("extra_id").get(), tuple[int | None])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
