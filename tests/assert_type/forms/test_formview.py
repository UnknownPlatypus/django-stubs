from __future__ import annotations

from typing import TYPE_CHECKING

from django.forms import models
from django.views.generic.edit import FormView
from typing_extensions import override

if TYPE_CHECKING:
    from django.http import HttpResponse


def formview_form_valid_proper_type() -> None:
    class RegistrationForm(models.ModelForm): ...  # pyright: ignore[reportMissingTypeArgument]

    class RegistrationViewNoGeneric(FormView):  # pyright: ignore[reportMissingTypeArgument, reportUnusedClass]
        form_class = RegistrationForm
        template_name = "web_app/registration.html"

        @override
        def form_valid(self, form: RegistrationForm) -> HttpResponse:
            form.save()
            return super().form_valid(form)  # pyright: ignore[reportUnknownMemberType]

    class RegistrationViewWithGeneric(FormView[RegistrationForm]):  # pyright: ignore[reportUnusedClass]
        form_class = RegistrationForm
        template_name = "web_app/registration.html"

        @override
        def form_valid(self, form: RegistrationForm) -> HttpResponse:
            form.save()
            return super().form_valid(form)
