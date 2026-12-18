# Settings of the mypy run over `tests/docs_snippets`, see `scripts/docs_snippets.py`.
from __future__ import annotations

import os
import pathlib

import django_stubs_ext

django_stubs_ext.monkeypatch()

_APPS_ROOT = pathlib.Path(__file__).resolve().parent.parent / "tests" / "docs_snippets"
# The generator imports one page at a time, to find the snippets that can't be imported.
_ONLY_APPS = os.environ.get("DOCS_SNIPPETS_APPS")

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.admin",
    "django.contrib.contenttypes",
    "django.contrib.flatpages",
    "django.contrib.redirects",
    "django.contrib.sessions",
    "django.contrib.sites",
    *(
        _ONLY_APPS.split(",")
        if _ONLY_APPS is not None
        else sorted(f"tests.docs_snippets.{models_py.parent.name}" for models_py in _APPS_ROOT.glob("*/models.py"))
    ),
]
