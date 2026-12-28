from __future__ import annotations

from typing import assert_type

from django.db import models

from .main import Inventory as Inventory


class Band(models.Model):
    pass


def model_imported_from_different_file() -> None:
    assert_type(Inventory.objects, models.Manager[Inventory, models.QuerySet[Inventory, Inventory]])
    assert_type(Band.objects, models.Manager[Band, models.QuerySet[Band, Band]])
