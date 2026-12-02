from __future__ import annotations

from typing import TYPE_CHECKING

from django.contrib.auth.decorators import user_passes_test
from django.urls import reverse, reverse_lazy

if TYPE_CHECKING:
    from django.http import HttpRequest, HttpResponse

reversed_url = reverse("url")
lazy_url = reverse_lazy("namespace:url")


# zuban skips the field descriptor in a `bool | BooleanField` union: https://github.com/zubanls/zuban/issues/TODO
@user_passes_test(lambda user: user.is_active, login_url=reversed_url)  # zuban: ignore[arg-type]
def my_view1(request: HttpRequest) -> HttpResponse:
    raise NotImplementedError


# zuban skips the field descriptor in a `bool | BooleanField` union: https://github.com/zubanls/zuban/issues/TODO
@user_passes_test(lambda user: user.is_active, login_url=lazy_url)  # zuban: ignore[arg-type]
def my_view2(request: HttpRequest) -> HttpResponse:
    raise NotImplementedError
