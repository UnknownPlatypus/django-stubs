from __future__ import annotations

from django import forms
from django.contrib.postgres.forms import SimpleArrayField


class MyForm(forms.Form):
    lots_of_dates = SimpleArrayField(forms.DateField(), required=False)


def postgres_forms_simple_array_field() -> None:
    MyForm()
