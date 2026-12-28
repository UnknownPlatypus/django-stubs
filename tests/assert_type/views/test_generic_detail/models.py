from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import models
from django.views.generic import DetailView
from typing_extensions import override

if TYPE_CHECKING:
    from django.db.models import QuerySet


class MyModel(models.Model): ...


def generic_detail_view() -> None:
    class MyDetailView(DetailView[MyModel]):  # pyright: ignore[reportUnusedClass]
        model = MyModel
        queryset = MyModel.objects.all()

        @override
        def get_queryset(self) -> QuerySet[MyModel]:
            self.get_object(super().get_queryset())
            return super().get_queryset()
