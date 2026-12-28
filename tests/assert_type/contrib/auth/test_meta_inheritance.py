from __future__ import annotations

from django.contrib.auth.forms import BaseUserCreationForm, UserChangeForm
from django.contrib.auth.models import AbstractUser


def test_abstract_user_meta_inheritance() -> None:
    class CustomUser(AbstractUser):  # pyright: ignore[reportUnusedClass]
        class Meta(AbstractUser.Meta):
            pass


def test_auth_form_meta_inheritance() -> None:
    class CustomUserCreationForm(BaseUserCreationForm):  # pyright: ignore[reportMissingTypeArgument, reportUnusedClass]
        class Meta(BaseUserCreationForm.Meta):
            pass

    class CustomUserChangeForm(UserChangeForm):  # pyright: ignore[reportMissingTypeArgument, reportUnusedClass]
        class Meta(UserChangeForm.Meta):
            pass
