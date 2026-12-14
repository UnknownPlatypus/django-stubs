from __future__ import annotations

import sys
import uuid
from typing import assert_type

from django.db import models


class Author(models.Model):
    pass


class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE, swappable=False)
    editor = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    sequel = models.ForeignKey("self", on_delete=models.SET_NULL, null=True)


class Profile(models.Model):
    user = models.OneToOneField(Author, on_delete=models.CASCADE, swappable=False)
    mentor = models.OneToOneField(Author, on_delete=models.SET_NULL, null=True)
    best_book = models.OneToOneField("test_related_forward.Book", on_delete=models.CASCADE)


# `DB_CASCADE`/`DB_SET_NULL` are only available in Django 6.1+ but we test against Django 5.2.x on Python < 3.12.
if sys.version_info >= (3, 12):

    class Review(models.Model):
        book = models.ForeignKey(Book, on_delete=models.DB_CASCADE)
        author = models.OneToOneField(Author, on_delete=models.DB_SET_NULL)


def test_related() -> None:
    assert_type(Book().author, Author)
    assert_type(Profile().user, Author)


def class_reference_with_null_true_is_optional() -> None:
    assert_type(Book().editor, Author | None)
    assert_type(Profile().mentor, Author | None)
    Book().editor = None
    Book().author = None  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]  # pyrefly: ignore[bad-assignment]


def lazy_reference_is_only_resolved_by_django_aware_checkers() -> None:
    # TODO: missing Django support in pyright and ty, a lazy reference reads `Any` there.
    # See https://github.com/typeddjango/django-stubs/issues/579 and https://github.com/astral-sh/ty/issues/1018.
    assert_type(Book().sequel, Book | None)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    assert_type(Profile().best_book, Book)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]


def non_literal_null_is_deprecated(flag: bool) -> None:
    models.ForeignKey(Author, on_delete=models.CASCADE, null=flag)  # type: ignore[deprecated]  # pyright: ignore[reportDeprecated]  # pyrefly: ignore[deprecated]  # ty: ignore[deprecated]
    models.OneToOneField(Author, on_delete=models.CASCADE, null=flag)  # type: ignore[deprecated]  # pyright: ignore[reportDeprecated]  # pyrefly: ignore[deprecated]  # ty: ignore[deprecated]


def single_type_arg_is_also_the_get_type(fk: models.ForeignKey[Author], book: Book) -> None:
    assert_type(fk.__get__(book, Book), Author)


class Annotated(models.Model):
    # pyrefly and ty accept the mismatch, ty on purpose: https://github.com/astral-sh/ty/issues/4977
    author: models.ForeignKey[Author] = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)  # type: ignore[assignment]  # pyright: ignore[reportAssignmentType]
    profile: models.OneToOneField[Author] = models.OneToOneField(Author, on_delete=models.SET_NULL, null=True)  # type: ignore[assignment]  # pyright: ignore[reportAssignmentType]
    editor: models.ForeignKey[Author | None] = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)


def annotation_matching_the_call_is_kept() -> None:
    assert_type(Annotated().editor, Author | None)


class SpecialAuthor(Author):
    pass


class Reader(models.Model):
    pass


class Tag(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)


class Library(models.Model):
    books = models.ManyToManyField(Book)
    tags = models.ManyToManyField(Tag)


def relation_takes_an_instance_of_the_related_model(book: Book, profile: Profile) -> None:
    book.author = SpecialAuthor()
    book.editor = Author()
    book.author = Reader()  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    book.author = 123  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    book.editor = Reader()  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    profile.user = Reader()  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    profile.user = None  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]


def many_to_many_rejects_direct_assignment(library: Library) -> None:
    library.books = [Book()]  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]


def many_to_many_manager_yields_the_target_model(library: Library, author: Author) -> None:
    assert_type(library.books.all(), models.QuerySet[Book, Book])
    assert_type(library.books.filter(author=author), models.QuerySet[Book, Book])
    assert_type(library.books.create(author=author), Book)
    library.books.add(Book(), 1)
    library.books.add("Dune")  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-argument-type]


def many_to_many_keys_take_the_target_primary_key_type(library: Library, tag_id: uuid.UUID) -> None:
    # TODO: missing Django support in pyright and ty, they keep the stubs' `int` key.
    # See https://github.com/typeddjango/django-stubs/issues/579 and https://github.com/astral-sh/ty/issues/1018.
    library.tags.add(tag_id)  # pyright: ignore[reportArgumentType]  # ty: ignore[invalid-argument-type]
    library.tags.remove(tag_id)  # pyright: ignore[reportArgumentType]  # ty: ignore[invalid-argument-type]
    library.tags.set([tag_id])  # pyright: ignore[reportArgumentType]  # ty: ignore[invalid-argument-type]
    library.tags.add(42)  # type: ignore[arg-type]  # pyrefly: ignore[bad-argument-type]
