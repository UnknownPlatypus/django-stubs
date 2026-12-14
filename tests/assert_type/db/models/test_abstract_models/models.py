from __future__ import annotations

import uuid
from typing import Any, Final, assert_type

from django.db import models

# pyright has no Django support: no automatic `id`, `pk` is `Any`, and each `Meta` must subclass the one it overrides.
# See https://github.com/typeddjango/django-stubs/issues/579
# pyrefly gives abstract models an automatic `id: int` that children inherit, so it misses every `.id` error below.
# See https://github.com/pyrefly-org/pyrefly/issues/5899


class AbstractBook(models.Model):
    title = models.CharField(max_length=200)

    class Meta:
        abstract = True


class Ebook(AbstractBook):
    file_size = models.IntegerField()


class Book(AbstractBook):
    isbn = models.CharField(max_length=13, primary_key=True)


def concrete_children_of_an_abstract_model_get_an_automatic_id(
    abstract: AbstractBook, ebook: Ebook, book: Book
) -> None:
    abstract.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    assert_type(ebook.id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]
    assert_type(ebook.pk, int)  # pyright: ignore[reportAssertTypeFailure]
    book.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    assert_type(book.pk, str)  # pyright: ignore[reportAssertTypeFailure]


class NotAbstract(AbstractBook):
    class Meta(AbstractBook.Meta):
        ordering = ["id"]


class StillAbstract(AbstractBook):
    class Meta(AbstractBook.Meta):
        abstract = True


# Django reads only the model's own `Meta`, it needn't subclass the parent's
class OwnMeta(AbstractBook):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        ordering = ["title"]


class Options:
    abstract = True


class AbstractFromOptions(models.Model):
    class Meta(Options):
        pass


def django_resets_abstract_on_an_abstract_model_meta(
    not_abstract: NotAbstract, still_abstract: StillAbstract, from_options: AbstractFromOptions
) -> None:
    assert_type(not_abstract.id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]
    still_abstract.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    from_options.id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]


class AbstractHasId(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)

    class Meta:
        abstract = True


class UUIDBook(AbstractHasId, AbstractBook):  # pyright: ignore[reportIncompatibleVariableOverride]
    pass


def inherited_primary_key_is_kept(book: UUIDBook) -> None:
    assert_type(book.id, uuid.UUID)
    assert_type(book.pk, uuid.UUID)  # pyright: ignore[reportAssertTypeFailure]


# pyright only checks overrides of annotated attributes
class BadName(AbstractBook):
    title: int  # type: ignore[assignment]  # pyrefly: ignore[bad-override]  # ty: ignore[incompatible-attribute-override]


class ActiveBase(models.Model):
    is_active: bool | models.BooleanField[bool, bool]  # pyright: ignore[reportUninitializedInstanceVariable]

    class Meta:
        abstract = True


class ActiveChild(ActiveBase):
    # pyrefly reads the field types wrong: https://github.com/pyrefly-org/pyrefly/issues/5900
    is_active = models.BooleanField()  # pyrefly: ignore[bad-override]


class Counter(models.Model):
    count = models.IntegerField()

    class Meta:
        abstract = True


# pyrefly misses the three errors below: https://github.com/pyrefly-org/pyrefly/issues/5900
class AnnotatedCounter(Counter):
    def reset(self) -> None:
        self.count: int = "123"  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment, incompatible-mutable-override]


class FinalCounter(Counter):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        # pyright misses this read-only override of a writable field
        self.count: Final[int] = 1  # type: ignore[misc]  # ty: ignore[incompatible-attribute-override]

    def reset(self) -> None:
        # ty misses this write
        self.count = 2  # type: ignore[misc]  # pyright: ignore[reportAttributeAccessIssue]


class BytesSetter(models.Model):
    class Meta:
        abstract = True

    @property
    def count(self) -> int:
        return 1

    @count.setter
    def count(self, value: bytes) -> None:
        pass


# The field doesn't accept the `bytes` the property setter takes
class BadFieldSetter(BytesSetter):
    count = models.IntegerField()  # type: ignore[override]  # pyright: ignore[reportIncompatibleMethodOverride, reportAssignmentType]  # pyrefly: ignore[bad-override-mutable-attribute]  # ty: ignore[incompatible-property-override]
