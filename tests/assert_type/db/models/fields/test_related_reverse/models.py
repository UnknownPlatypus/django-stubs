from __future__ import annotations

from typing import assert_type

from django.db import models

from django_stubs_ext.db.models.manager import RelatedManager


class Author(models.Model):
    pass


class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    editor = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, related_name="edited_books")


class Review(models.Model):
    reviewer = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="+")


def foreign_key_adds_an_id_attribute(book: Book) -> None:
    # pyrefly misses `<fk>_id` with django-stubs: https://github.com/pyrefly-org/pyrefly/issues/5900
    # ty reads `Any` with django-stubs: https://github.com/astral-sh/ruff/pull/29731
    assert_type(book.author_id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[type-assertion-failure]
    assert_type(book.editor_id, int | None)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[type-assertion-failure]


def reverse_accessor_is_a_related_manager() -> None:
    # TODO: missing Django support in pyright and ty.
    # See https://github.com/typeddjango/django-stubs/issues/579 and https://github.com/astral-sh/ty/issues/1018.
    assert_type(Author().book_set, RelatedManager[Book])  # pyright: ignore[reportAttributeAccessIssue, reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Author().edited_books, RelatedManager[Book])  # pyright: ignore[reportAttributeAccessIssue, reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]


def plus_related_name_hides_the_reverse_accessor() -> None:
    Author().review_set  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
