from __future__ import annotations

from typing import assert_type

from django.contrib.auth.models import AnonymousUser, Group, User
from django.http.request import HttpRequest


def request_object_user_can_be_discriminated() -> None:
    request = HttpRequest()
    assert_type(request.user, User | AnonymousUser)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    if not request.user.is_anonymous:
        assert_type(request.user, User)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    if request.user.is_authenticated:
        assert_type(request.user, User)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
        assert_type(request.user.groups.all().get(), Group)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
