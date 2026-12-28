from __future__ import annotations

from django.db import models


class JSONField(models.TextField):
    pass  # incomplete


class Base(models.Model):
    dct: models.Field[dict[str, str], dict[str, str]] = JSONField()  # pyright: ignore[reportAssignmentType]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]


class Child(Base):
    pass


def mro_is_walked_for_field_annotations() -> None:
    Child.objects.create(dct={"hello": "world"})  # no errors
