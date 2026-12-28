from __future__ import annotations

from django.db import models


class Third(models.Model):
    fourths = models.ManyToManyField("test_related_lazy_third.Fourth", blank=True)  # pyright: ignore[reportUnknownVariableType]


class Fourth(models.Model): ...
