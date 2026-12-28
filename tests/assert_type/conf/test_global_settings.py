from __future__ import annotations

from collections.abc import Sequence
from typing import assert_type

from django.conf import settings


def global_settings_are_always_loaded() -> None:
    assert_type(settings.AUTH_USER_MODEL, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(settings.AUTHENTICATION_BACKENDS, Sequence[str])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
