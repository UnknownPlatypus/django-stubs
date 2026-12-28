from __future__ import annotations

import typing

from django.db import models
from django.db.models import Prefetch
from typing_extensions import TypeVar

T = TypeVar("T", bound="models.Model")


class BaseManager(models.Manager[T]): ...


class BaseObject(models.Model):
    objects = BaseManager["BaseObject"]()  # pyrefly: ignore[not-a-type]


class ObjectQuerySet(models.QuerySet["Object"]): ...


class ObjectManager(BaseManager["Object"]): ...


class Object(BaseObject):
    objects: typing.ClassVar = ObjectManager.from_queryset(ObjectQuerySet)()


class OtherObject(models.Model): ...


class RelatedObject(models.Model):
    object = models.ForeignKey(Object, on_delete=models.CASCADE, related_name="related_objects")
    other_object = models.ForeignKey(OtherObject, on_delete=models.CASCADE)


def prefetch_related_from_queryset_incompatible_type() -> None:
    Object.objects.prefetch_related(Prefetch("related_objects")).all()

    Object.objects.prefetch_related(
        Prefetch("related_objects", queryset=RelatedObject.objects.select_related("other_object"))
    ).all()
