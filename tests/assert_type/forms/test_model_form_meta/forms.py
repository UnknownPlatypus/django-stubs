from __future__ import annotations

from django import forms


class FormBase(forms.ModelForm):  # pyright: ignore[reportMissingTypeArgument]
    pass


class ArticleFormBase(FormBase):
    pass


class CategoryFormBase(FormBase):
    pass
