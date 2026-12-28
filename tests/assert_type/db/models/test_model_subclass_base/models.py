from __future__ import annotations

from typing import assert_type

from django.db import models

from .utils import MyBaseModel


class User(MyBaseModel):
    username = models.CharField(max_length=100)


def fields_recognized_if_base_model_is_subclass_of_models_model() -> None:
    assert_type(User().username, str)
