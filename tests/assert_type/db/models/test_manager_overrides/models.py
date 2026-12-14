"""Overriding `Manager.create()` with a narrowed return type.

Regression test for https://github.com/typeddjango/django-stubs/issues/578.
"""

from __future__ import annotations

from typing import Annotated, Any, Final, assert_type

from django.db import models
from typing_extensions import override

# ---------------------------------------------------------------------------
# Unparametrized manager: the plugin re-parametrizes it with the model it's on
# ---------------------------------------------------------------------------


class ArticleManager(models.Manager):  # pyright: ignore[reportMissingTypeArgument]
    # Without a type parameter, the inherited `create()` returns the unsolved `_T`, so narrowing it is an error.
    # Only mypy checks the override against `_T`, the other type checkers treat it as unknown.
    @override
    def create(self, **kwargs: Any) -> Article:  # type: ignore[override]
        return super().create(**kwargs)  # type: ignore[return-value]  # pyright: ignore[reportUnknownVariableType]


class Article(models.Model):
    objects = ArticleManager()


def override_manager_create_no_type_param() -> None:
    assert_type(Article.objects.create(), Article)


# ---------------------------------------------------------------------------
# Manager parametrized with the model it's assigned to
# ---------------------------------------------------------------------------


class BookManager(models.Manager["Book"]):
    @override
    def create(self, **kwargs: Any) -> Book:
        return super().create(**kwargs)


class Book(models.Model):
    objects = BookManager()


def override_manager_create_with_type_param() -> None:
    assert_type(Book.objects.create(), Book)


# ---------------------------------------------------------------------------
# Manager parametrized with another model than the one it's assigned to
# ---------------------------------------------------------------------------


class ReviewManager(models.Manager["Author"]):
    # The type parameter, not the model the manager ends up on, drives what the inherited `create()` returns.
    @override
    def create(self, **kwargs: Any) -> Review:  # type: ignore[override]  # pyright: ignore[reportIncompatibleMethodOverride]  # pyrefly: ignore[bad-override]  # ty: ignore[incompatible-method-override]
        return super().create(**kwargs)  # type: ignore[return-value]  # pyright: ignore[reportReturnType]  # pyrefly: ignore[bad-return]  # ty: ignore[invalid-explicit-return]


class Review(models.Model):
    objects = ReviewManager()  # pyright: ignore[reportGeneralTypeIssues]


class Author(models.Model):
    pass


def override_manager_create_with_incoherent_type_param() -> None:
    assert_type(Review.objects.create(), Review)


# ---------------------------------------------------------------------------
# A `Final` manager can't be redeclared or reassigned
# ---------------------------------------------------------------------------


class ShelfQuerySet(models.QuerySet["Shelf"]): ...


class Shelf(models.Model):
    books: Final[models.Manager[Shelf]] = models.Manager()
    archived: Final[Annotated[models.Manager[Shelf], "Read-only"]] = models.Manager()


class WallShelf(Shelf):
    books = ShelfQuerySet.as_manager()  # type: ignore[misc]  # pyright: ignore[reportGeneralTypeIssues]  # pyrefly: ignore[bad-override]  # ty: ignore[override-of-final-variable]
    archived = ShelfQuerySet.as_manager()  # type: ignore[misc]  # pyright: ignore[reportGeneralTypeIssues]  # pyrefly: ignore[bad-override]  # ty: ignore[override-of-final-variable]


def final_manager_reassignment_is_banned() -> None:
    # pyrefly misses it: https://github.com/pyrefly-org/pyrefly/pull/5978
    Shelf.books = Shelf.books  # type: ignore[misc]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]
