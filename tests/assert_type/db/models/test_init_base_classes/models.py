from __future__ import annotations

from django.db import models


class BaseUser(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()


class ChildUser(BaseUser):
    lastname = models.CharField(max_length=100)


def arguments_to_init_combined_from_base_classes() -> None:
    ChildUser(name="Max", age=12, lastname="Lastname")
