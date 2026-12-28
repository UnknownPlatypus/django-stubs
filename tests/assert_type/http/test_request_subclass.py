from __future__ import annotations

from typing import assert_type

from django.contrib.auth.models import AnonymousUser, User
from django.http.request import HttpRequest


def subclass_request_not_changed_user_type() -> None:
    class MyRequest(HttpRequest):
        foo: int  # Just do something  # pyright: ignore[reportUninitializedInstanceVariable]

    request = MyRequest()
    assert_type(request.user, User | AnonymousUser)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]


def subclass_request_changed_user_type() -> None:
    class MyRequest(HttpRequest):
        user: User  # Override the type of user  # pyright: ignore[reportIncompatibleVariableOverride]  # pyrefly: ignore[bad-override-mutable-attribute]  # ty: ignore[incompatible-mutable-override]

    request = MyRequest()
    assert_type(request, MyRequest)
    assert_type(request.user, User)
