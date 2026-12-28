from __future__ import annotations

from typing import assert_type

from django.db import models

from django_stubs_ext.db.models.manager import RelatedManager


class MyModel(models.Model):
    broken = models.ManyToManyField("Missing", related_name="mymodels")  # type: ignore[var-annotated]  # pyright: ignore[reportUnknownVariableType]


class Other(models.Model):
    field = models.ForeignKey(MyModel, related_name="others", on_delete=models.CASCADE)


def test_processes_other_relations_when_one_field_is_broken() -> None:
    assert_type(MyModel().others, RelatedManager[Other, models.QuerySet[Other, Other]])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
