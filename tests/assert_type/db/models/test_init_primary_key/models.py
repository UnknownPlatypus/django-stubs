from __future__ import annotations

from django.db import models


class MyUser1(models.Model):
    mypk = models.CharField(primary_key=True)


class MyUser2(models.Model):
    name = models.CharField(max_length=100)


def pk_refers_to_primary_key_and_could_be_passed_to_init() -> None:
    MyUser1(pk="hello")
    MyUser2(pk=1, name="maxim")


class MyModel(models.Model):
    name = models.CharField(max_length=100)


def if_no_explicit_primary_key_id_can_be_passed() -> None:
    MyModel(id=1, name="maxim")
