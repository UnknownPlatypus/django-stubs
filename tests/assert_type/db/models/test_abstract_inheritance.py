from __future__ import annotations

from django.db import models


def test_inheritance_from_abstract_model_does_not_fail_if_field_with_id_exists() -> None:
    class Abstract(models.Model):
        class Meta:
            abstract = True

    class User(Abstract):  # pyright: ignore[reportUnusedClass]
        id = models.AutoField(primary_key=True)
