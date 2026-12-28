from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models.manager import Manager
from django.db.models.query import QuerySet
from django.shortcuts import get_list_or_404, get_object_or_404


class MyModel(models.Model):
    pass


def get_object_or_404_returns_proper_types() -> None:
    assert_type(get_object_or_404(MyModel), MyModel)
    assert_type(MyModel.objects, Manager[MyModel, QuerySet[MyModel, MyModel]])
    assert_type(get_object_or_404(MyModel.objects), MyModel)
    assert_type(get_object_or_404(MyModel.objects.get_queryset()), MyModel)

    assert_type(get_list_or_404(MyModel), list[MyModel])
    assert_type(get_list_or_404(MyModel.objects), list[MyModel])
    assert_type(get_list_or_404(MyModel.objects.get_queryset()), list[MyModel])
