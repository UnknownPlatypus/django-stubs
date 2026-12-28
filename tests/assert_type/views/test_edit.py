from __future__ import annotations

from typing import TYPE_CHECKING

from django.contrib.auth.views import LoginView
from django.http import HttpResponseRedirect
from typing_extensions import override

if TYPE_CHECKING:
    from django.contrib.auth.forms import AuthenticationForm


def login_form_form_valid_typechecks() -> None:
    class MyLoginView(LoginView):  # pyright: ignore[reportUnusedClass]
        @override
        def form_valid(self, form: AuthenticationForm) -> HttpResponseRedirect:
            """Ensure that form can have type AuthenticationForm."""
            form.get_user()
            return HttpResponseRedirect(self.get_success_url())
