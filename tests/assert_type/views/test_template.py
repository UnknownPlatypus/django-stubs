from __future__ import annotations

from types import MappingProxyType

from django.views.generic import TemplateView


def generic_template_view_mutable_extra_context() -> None:
    class MyTemplateView(TemplateView):  # pyright: ignore[reportUnusedClass]
        template_name = "template.html"
        extra_context = {}


def generic_template_view_immutable_extra_context() -> None:
    class MyTemplateView(TemplateView):  # pyright: ignore[reportUnusedClass]
        template_name = "template.html"
        extra_context = MappingProxyType({})
