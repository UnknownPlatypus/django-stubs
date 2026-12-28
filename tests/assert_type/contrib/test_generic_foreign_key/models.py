from __future__ import annotations

from typing import Any, assert_type

from django.contrib.contenttypes import fields
from django.contrib.contenttypes.fields import ReverseGenericManyToOneDescriptor
from django.db import models
from django.db.models import QuerySet

from django_stubs_ext.db.models.manager import RelatedManager


class User(models.Model):
    pass


class Tag(models.Model):
    content_object = fields.GenericForeignKey()


def generic_foreign_key_could_point_to_any_model_and_is_always_optional() -> None:
    myuser = User()
    Tag(content_object=None)
    Tag(content_object=myuser)
    Tag.objects.create(content_object=None)
    Tag.objects.create(content_object=myuser)
    assert_type(Tag().content_object, Any | None)


class Order(models.Model):
    content_object = fields.GenericForeignKey()


class Contract(models.Model):
    orders = fields.GenericRelation(Order)
    orders_by_name = fields.GenericRelation("test_generic_foreign_key.Order")


def generic_relation_is_typed_as_a_manager_of_its_related_model() -> None:
    assert_type(Contract().orders, RelatedManager[Order, QuerySet[Order, Order]])
    assert_type(Contract().orders_by_name, RelatedManager[Order, QuerySet[Order, Order]])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Contract.orders, ReverseGenericManyToOneDescriptor[Order])
    assert_type(Contract().orders.get(pk=1).content_object, Any | None)
