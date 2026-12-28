from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models.fields.related import ForeignObject
from django.db.models.fields.related_descriptors import ReverseManyToOneDescriptor

from django_stubs_ext.db.models.manager import RelatedManager


class Model1(models.Model):
    type = models.TextField()
    ref = models.TextField()


class Model2(models.Model):
    name = models.TextField()

    model_1_type = models.TextField()
    model_2_ref = models.TextField()

    model_1 = ForeignObject(
        Model1,
        to_fields=["type", "ref"],
        from_fields=["model_1_type", "model_2_ref"],
        on_delete=models.CASCADE,
        related_name="model_2s",
    )


def test_related_name_foreign_object_multi_column() -> None:
    assert_type(Model2.model_1.field, ForeignObject[Model1, Model1])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Model2().model_1, Model1)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Model1.model_2s, ReverseManyToOneDescriptor[Model2, models.QuerySet[Model2, Model2]])  # pyright: ignore[reportArgumentType, reportAssertTypeFailure]  # pyrefly: ignore[assert-type, bad-argument-type]  # ty: ignore[invalid-attribute-access, type-assertion-failure]
    assert_type(Model1().model_2s, RelatedManager[Model2, models.QuerySet[Model2, Model2]])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
