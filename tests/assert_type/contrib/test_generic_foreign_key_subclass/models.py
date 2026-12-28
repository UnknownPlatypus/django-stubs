from __future__ import annotations

from typing import Any, assert_type

from django.contrib.contenttypes import fields
from django.db import models


class User(models.Model):
    pass


class Tag(models.Model):
    content_object = fields.GenericForeignKey()


# Simulate a GenericForeignKey subclass without type infos.
Tag.content_object.__class__ = type("MyGenericForeignKey", (fields.GenericForeignKey,), {})  # pyright: ignore[reportAttributeAccessIssue]


def generic_foreign_key_subclass_could_point_to_any_model_and_is_always_optional() -> None:
    myuser = User()
    Tag(content_object=None)
    Tag(content_object=myuser)
    Tag.objects.create(content_object=None)
    Tag.objects.create(content_object=myuser)
    assert_type(Tag().content_object, Any | None)
