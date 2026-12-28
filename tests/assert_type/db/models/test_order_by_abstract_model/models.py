from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import models

if TYPE_CHECKING:
    from django.db.models import QuerySet


class AbstractModel(models.Model):
    class Meta:
        abstract = True


class ConcreteModel(AbstractModel):
    pass


# Regression test for https://github.com/typeddjango/django-stubs/issues/3184
# Abstract models have _meta.pk = None, which caused an AttributeError crash
# in Django's Query.names_to_path() when validating order_by lookups.
def order_by_abstract_model_no_crash() -> None:
    def test(qs: QuerySet[AbstractModel]) -> None:  # pyright: ignore[reportUnusedFunction]
        qs.order_by("pk")
