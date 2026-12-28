from __future__ import annotations

from typing import assert_type

from django.db import models
from django.db.models.base import ModelState


class MyUser(models.Model):
    pass


def state_attribute_has_a_type_of_model_state() -> None:
    user = MyUser(pk=1)
    assert_type(user._state, ModelState)
