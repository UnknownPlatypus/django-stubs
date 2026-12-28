from __future__ import annotations

from typing import assert_type

from django import forms
from django.db import models
from django.views.generic.edit import CreateView, UpdateView


class Article(models.Model):
    pass


def generic_form_views() -> None:
    class ArticleModelForm(forms.ModelForm[Article]):
        class Meta:
            model = Article

    class MyCreateView(CreateView[Article, ArticleModelForm]):  # pyright: ignore[reportUnusedClass]
        def some(self) -> None:
            assert_type(self.get_form_class(), type[ArticleModelForm])

    class MyUpdateView(UpdateView[Article, ArticleModelForm]):  # pyright: ignore[reportUnusedClass]
        def some(self) -> None:
            assert_type(self.get_form_class(), type[ArticleModelForm])
