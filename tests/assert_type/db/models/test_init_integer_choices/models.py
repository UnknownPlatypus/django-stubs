from __future__ import annotations

from django.db import models


class MyModel(models.Model):
    day = models.CharField(max_length=3, choices=((1, "Fri"), (2, "Sat")))


def charfield_with_integer_choices() -> None:
    MyModel(day=1)
