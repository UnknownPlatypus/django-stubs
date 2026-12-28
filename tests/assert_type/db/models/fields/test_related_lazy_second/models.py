from __future__ import annotations

from django.db import models


class Second(models.Model):
    first = models.ForeignKey("test_related_lazy_first.First", on_delete=models.CASCADE)
    third = models.ForeignKey("test_related_lazy_third.Third", on_delete=models.CASCADE)
