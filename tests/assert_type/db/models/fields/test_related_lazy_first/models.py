from __future__ import annotations

from django.db import models


class First(models.Model):
    thirds = models.ManyToManyField("test_related_lazy_third.Third", through="test_related_lazy_second.Second")  # pyright: ignore[reportUnknownVariableType]
