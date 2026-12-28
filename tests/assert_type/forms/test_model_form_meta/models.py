from __future__ import annotations

from django import forms
from django.db import models

from tests.assert_type.forms.test_model_form_meta.forms import ArticleFormBase, CategoryFormBase


class Article(models.Model):
    pass


class Category(models.Model):
    pass


def no_incompatible_meta_nested_class_false_positive() -> None:
    class ArticleForm(forms.ModelForm):  # pyright: ignore[reportMissingTypeArgument]
        class Meta:
            model = Article
            fields = "__all__"

    class CategoryForm(forms.ModelForm):  # pyright: ignore[reportMissingTypeArgument]
        class Meta:
            model = Category
            fields = "__all__"

    class CompositeForm(ArticleForm, CategoryForm):  # pyright: ignore[reportIncompatibleVariableOverride, reportUnusedClass]  # pyrefly: ignore[inconsistent-inheritance]
        pass


def no_incompatible_meta_nested_class_false_positive_through_indirect_bases() -> None:
    class ArticleForm(ArticleFormBase):
        class Meta:
            fields = "__all__"

    class CategoryForm(CategoryFormBase):
        class Meta:
            exclude = ("id",)

    class CompositeForm(ArticleForm, CategoryForm):  # pyright: ignore[reportIncompatibleVariableOverride, reportUnusedClass]  # pyrefly: ignore[inconsistent-inheritance]
        pass
