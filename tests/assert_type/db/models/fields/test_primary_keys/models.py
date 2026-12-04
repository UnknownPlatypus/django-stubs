from __future__ import annotations

import uuid
from typing import assert_type

from django.db import models

# pyright has no Django support, it reads `pk` as `Any` and misses `id`:
# https://github.com/typeddjango/django-stubs/issues/579


class Author(models.Model):
    name = models.CharField(max_length=100)


class Translator(Author):
    pass


def implicit_id_is_the_primary_key(author: Author, translator: Translator) -> None:
    assert_type(author.id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]
    assert_type(author.pk, int)  # pyright: ignore[reportAssertTypeFailure]
    assert_type(translator.id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]
    assert_type(translator.pk, int)  # pyright: ignore[reportAssertTypeFailure]


class Magazine(models.Model):
    issn = models.CharField(max_length=9, primary_key=True)


class DigitalMagazine(Magazine):
    pass


def custom_primary_key_replaces_id(magazine: Magazine, digital: DigitalMagazine) -> None:
    assert_type(magazine.pk, str)  # pyright: ignore[reportAssertTypeFailure]
    magazine.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    assert_type(digital.pk, str)  # pyright: ignore[reportAssertTypeFailure]
    digital.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]


class Publisher(models.Model):
    id = models.CharField(max_length=13, primary_key=True)


class Imprint(Publisher):
    pass


def explicit_id_keeps_its_type(publisher: Publisher, imprint: Imprint) -> None:
    assert_type(publisher.id, str)
    assert_type(publisher.pk, str)  # pyright: ignore[reportAssertTypeFailure]
    assert_type(imprint.id, str)
    assert_type(imprint.pk, str)  # pyright: ignore[reportAssertTypeFailure]


class Book(models.Model):
    id = models.UUIDField(primary_key=True)
    isbn = models.CharField(max_length=13, unique=True)


class Ebook(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, primary_key=True)


class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, primary_key=True)


def relation_primary_key_is_the_related_primary_key(ebook: Ebook, review: Review) -> None:
    # ty reads `Any` with django-stubs: https://github.com/astral-sh/ruff/pull/29731
    # pyrefly misses `<fk>_id` with django-stubs: https://github.com/pyrefly-org/pyrefly/issues/5900
    assert_type(ebook.pk, uuid.UUID)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    assert_type(ebook.book_id, uuid.UUID)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[type-assertion-failure]
    ebook.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    assert_type(review.pk, uuid.UUID)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    assert_type(review.book_id, uuid.UUID)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[type-assertion-failure]
    review.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]


class EbookByIsbn(models.Model):
    book = models.OneToOneField(Book, to_field="isbn", on_delete=models.CASCADE, primary_key=True)


class ReviewByIsbn(models.Model):
    book = models.ForeignKey(Book, to_field="isbn", on_delete=models.CASCADE, primary_key=True)


def relation_primary_key_with_to_field_is_the_target_field(ebook: EbookByIsbn, review: ReviewByIsbn) -> None:
    # pyrefly ignores `to_field`: https://github.com/pyrefly-org/pyrefly/issues/5796
    # ty reads the related model with django-stubs: https://github.com/astral-sh/ruff/pull/29731
    # pyrefly misses `<fk>_id` with django-stubs: https://github.com/pyrefly-org/pyrefly/issues/5900
    assert_type(ebook.pk, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(ebook.book_id, str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(review.pk, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(review.book_id, str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
