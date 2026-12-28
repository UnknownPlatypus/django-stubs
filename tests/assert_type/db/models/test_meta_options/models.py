from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models.fields.related import ForeignKey
from django.db.models.fields.reverse_related import ManyToOneRel, OneToOneRel
from django.db.models.options import Options


class MyUser(models.Model):
    pass


def meta_attribute_has_a_type_of_current_model() -> None:
    assert_type(MyUser._meta, Options[MyUser])


class ModelA(models.Model): ...


class ModelB(models.Model):
    model_a = models.ForeignKey(ModelA, on_delete=models.CASCADE, related_query_name="model_b")
    model_a_bis = models.ForeignKey(ModelA, on_delete=models.CASCADE, related_name="model_b_bis")


class ModelC(models.Model):
    model_a = models.OneToOneField(ModelA, on_delete=models.CASCADE)


def get_field_reverse_relations() -> None:
    assert_type(ModelA._meta.get_field("model_b"), ManyToOneRel)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ModelA.modelb_set.field, ForeignKey[ModelB, ModelB])  # pyright: ignore[reportArgumentType, reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[invalid-attribute-access, missing-attribute, type-assertion-failure]

    assert_type(ModelA._meta.get_field("model_b_bis"), ManyToOneRel)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ModelA.model_b_bis.field, ForeignKey[ModelB, ModelB])  # pyright: ignore[reportArgumentType, reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[invalid-attribute-access, missing-attribute, type-assertion-failure]

    # The reverse o2o accessor is a two arg descriptor, not a field
    assert_type(ModelA._meta.get_field("modelc"), OneToOneRel)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
