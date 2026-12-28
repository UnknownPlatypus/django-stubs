from __future__ import annotations

from typing import assert_type

from django.conf import settings
from django.utils.functional import _StrPromise


def test_setting_login_urls() -> None:
    assert_type(settings.LOGIN_URL, str | _StrPromise)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(settings.LOGIN_REDIRECT_URL, str | _StrPromise)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(settings.LOGOUT_REDIRECT_URL, str | _StrPromise | None)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
