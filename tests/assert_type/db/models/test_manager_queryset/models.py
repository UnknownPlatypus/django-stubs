"""Managers and their querysets: declared with `Manager[Model, QuerySet]`, built by `as_manager()` or the default."""

from __future__ import annotations

import datetime
import uuid
from typing import TYPE_CHECKING, Any, Protocol, Self, assert_type

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.db import models
from django.db.models.manager import BaseManager
from django.db.models.query import QuerySet
from typing_extensions import TypeVar, override

if TYPE_CHECKING:
    from django_stubs_ext.db.models.manager import RelatedManager

# ---------------------------------------------------------------------------
# Declared queryset param: `Manager[Model, QuerySet]` flows through every chainable method
# ---------------------------------------------------------------------------


class BlogQuerySet(models.QuerySet["Blog"]):
    def queryset_method(self) -> int:
        return 0


class OtherBlogQuerySet(models.QuerySet["Blog"]): ...


class BlogManager(models.Manager["Blog", BlogQuerySet]):
    @override
    def get_queryset(self) -> BlogQuerySet:
        return BlogQuerySet(self.model, using=self._db)


class ConflictingBlogManager(models.Manager["Blog", BlogQuerySet]):
    # `get_queryset` has to return the declared queryset param
    @override
    def get_queryset(self) -> OtherBlogQuerySet:  # type: ignore[override]  # pyright: ignore[reportIncompatibleMethodOverride]  # pyrefly: ignore[bad-override]  # ty: ignore[incompatible-method-override]
        return OtherBlogQuerySet(self.model, using=self._db)


class Blog(models.Model):
    created_at = models.DateTimeField()
    objects = BlogManager()
    conflicting = ConflictingBlogManager()
    from_queryset = BlogQuerySet.as_manager()


def takes_a_plain_manager(manager: models.Manager[Blog]) -> None: ...


def declared_manager_is_a_plain_manager_of_its_model() -> None:
    takes_a_plain_manager(Blog.objects)


def as_manager_keeps_the_queryset_type() -> None:
    assert_type(Blog.from_queryset.all(), BlogQuerySet)
    assert_type(Blog.from_queryset.get(), Blog)
    assert_type(Blog.from_queryset.extra(where=["1=1"]), BlogQuerySet)


def related_manager_call_switches_to_the_named_manager(related: RelatedManager[Blog, BlogQuerySet]) -> None:
    assert_type(related.all(), BlogQuerySet)
    assert_type(related(manager="other").all(), QuerySet[Blog])


def manager_methods_return_the_declared_queryset_type_param() -> None:
    assert_type(Blog.objects, BlogManager)
    assert_type(Blog.objects.get_queryset(), BlogQuerySet)
    assert_type(Blog.objects.all(), BlogQuerySet)
    assert_type(Blog.objects.filter(), BlogQuerySet)
    assert_type(Blog.objects.only("id"), BlogQuerySet)
    assert_type(Blog.objects.extra(where=["1=1"]), BlogQuerySet)
    assert_type(Blog.objects.union(Blog.objects.all()), BlogQuerySet)
    assert_type(Blog.objects.all().queryset_method(), int)
    assert_type(Blog.objects.filter().queryset_method(), int)
    assert_type(Blog.objects.get_queryset().queryset_method(), int)
    assert_type(Blog.objects.get(), Blog)
    # Methods building a differently-typed queryset stay plain `QuerySet`
    assert_type(Blog.objects.dates("created_at", "day"), QuerySet[Blog, datetime.date])
    assert_type(Blog.objects.extra(select={"one": "1"}), QuerySet[Any, Any])


def custom_queryset_methods_return_self(qs: BlogQuerySet) -> None:
    assert_type(qs[:9], BlogQuerySet)
    assert_type(qs.none(), BlogQuerySet)
    assert_type(qs.extra(where=["1=1"]), BlogQuerySet)
    assert_type(qs.extra({"one": "1"}), QuerySet[Any, Any])
    assert_type(qs & qs, BlogQuerySet)
    assert_type(qs.get(), Blog)


# ---------------------------------------------------------------------------
# The default `objects` manager is inherited with the subclass as model
# Regression test for https://github.com/typeddjango/django-stubs/issues/1023
# ---------------------------------------------------------------------------


class UUIDModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class ConcreteChild(UUIDModel):
    name = models.CharField(max_length=100)


class UUIDAbstractModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class AbstractChild(UUIDAbstractModel):
    pass


class AbstractChildRelated(UUIDAbstractModel):
    child = models.ForeignKey(AbstractChild, on_delete=models.CASCADE)


def inherited_default_objects_manager() -> None:
    assert_type(UUIDModel.objects, models.Manager[UUIDModel])
    assert_type(ConcreteChild.objects, models.Manager[ConcreteChild])
    assert_type(AbstractChild.objects, models.Manager[AbstractChild])
    assert_type(AbstractChildRelated.objects, models.Manager[AbstractChildRelated])
    assert_type(ConcreteChild.objects.all(), QuerySet[ConcreteChild])


# ---------------------------------------------------------------------------
# A direct `BaseManager` subclass is a valid manager
# ---------------------------------------------------------------------------


class RawManager(BaseManager["RawModel"]):
    pass


class RawModel(models.Model):
    objects = RawManager()


def base_manager_direct_subclass() -> None:
    assert_type(RawModel.objects, RawManager)
    assert_type(RawModel.objects.get_queryset(), QuerySet[RawModel])


# ---------------------------------------------------------------------------
# A generic manager can set and read `_queryset_class`
# ---------------------------------------------------------------------------

_M = TypeVar("_M", bound=models.Model)


class GenericQuerySet(models.QuerySet[_M]): ...


class GenericManager(models.Manager[_M]):
    def build_queryset(self) -> QuerySet[_M]:
        return self._queryset_class(self.model, using=self._db)


class GenericQuerySetManager(GenericManager[_M]):
    _queryset_class = GenericQuerySet


# ---------------------------------------------------------------------------
# A custom manager method is inherited along with the manager
# Regression test for https://github.com/typeddjango/django-stubs/issues/1067#issuecomment-1216350505
# ---------------------------------------------------------------------------


class TenantUserManager(BaseUserManager):  # pyright: ignore[reportMissingTypeArgument]
    def create_user(self, email: str | None = None, password: str | None = None, is_staff: bool = False) -> None: ...


class PermissionsMixinFacade: ...


class TenantUser(AbstractBaseUser, PermissionsMixinFacade):
    objects = TenantUserManager()


class SiteUser(TenantUser):
    pass


def inherited_custom_manager_method() -> None:
    SiteUser.objects.create_user("foo@mail.com", "password", is_staff=True)
    SiteUser.objects.create_user("foo@mail.com", "password", is_staff=12)  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-argument-type]


# ---------------------------------------------------------------------------
# A manager on a class that is not a model keeps its explicit model
# ---------------------------------------------------------------------------


class BlogManagerHolder:
    blogs = models.Manager[Blog]()


def manager_outside_a_model_keeps_its_model() -> None:
    assert_type(BlogManagerHolder.blogs.get(), Blog)


# ---------------------------------------------------------------------------
# `as_manager()` copies the queryset's public methods onto the manager
# ---------------------------------------------------------------------------
# pyright and ty only see `Manager[Model, QuerySet]`, without the copied methods.
# See https://github.com/typeddjango/django-stubs/issues/579 and https://github.com/astral-sh/ty/issues/1018.


class Tag(models.Model):
    name = models.CharField(max_length=50)


class EntryQuerySet(models.QuerySet["Entry"]):
    def published(self) -> EntryQuerySet:
        return self.filter(published=True)

    def word_count(self) -> int:
        return 0

    @staticmethod
    def max_word_count() -> int:
        return 1000

    def _drafts(self) -> EntryQuerySet:
        return self.filter(published=False)

    def tags(self) -> QuerySet[Tag]:
        return Tag.objects.all()

    def tag_names(self) -> QuerySet[Tag, str]:
        return Tag.objects.values_list("name", flat=True)

    @override
    def all(self, *, published: bool = False) -> Self:
        return self.filter(published=published)


class Entry(models.Model):
    published = models.BooleanField(default=False)
    objects = EntryQuerySet.as_manager()


class HasTags(Protocol):
    def tags(self) -> QuerySet[Tag]: ...


def takes_an_entry_manager(manager: models.Manager[Entry]) -> None: ...


def takes_tags(source: HasTags) -> None: ...


def as_manager_is_a_plain_manager_of_its_model() -> None:
    takes_an_entry_manager(Entry.objects)
    takes_an_entry_manager(Entry.objects.db_manager("replica"))
    assert_type(Entry.objects.all()[0], Entry)
    for entry in Entry.objects.all():
        assert_type(entry, Entry)
    # The queryset's own `all()` is reached through `get_queryset()`
    assert_type(Entry.objects.get_queryset().all(published=True), EntryQuerySet)


def as_manager_has_the_queryset_public_methods() -> None:
    assert_type(Entry.objects.published(), EntryQuerySet)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Entry.objects.word_count(), int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Entry.objects.db_manager("replica").word_count(), int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Entry.objects.max_word_count(), int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    takes_tags(Entry.objects)  # pyright: ignore[reportArgumentType]  # ty: ignore[invalid-argument-type]
    # Querysets of another model keep their model and row type
    assert_type(Entry.objects.tags().get(), Tag)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Entry.objects.tag_names().get(), str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Entry.objects.tag_names().create(), Tag)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]


def as_manager_leaves_out_what_django_does_not_copy() -> None:
    Entry.objects._drafts()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    Entry.objects.delete()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    Entry.objects.as_manager()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    iter(Entry.objects)  # type: ignore[call-overload]  # pyright: ignore[reportArgumentType, reportCallIssue]  # pyrefly: ignore[no-matching-overload]  # ty: ignore[no-matching-overload]


class NotAQuerySet:
    @classmethod
    def as_manager(cls) -> str:
        return "not a manager"


class Snippet(models.Model):
    label = NotAQuerySet.as_manager()


def as_manager_of_another_class_keeps_its_return_type() -> None:
    assert_type(Snippet.label, str)


# ---------------------------------------------------------------------------
# An `as_manager()` manager binds to the model class it is accessed on
# ---------------------------------------------------------------------------
# pyright and ty take the model from the queryset, unsolved for a generic one.
# See https://github.com/typeddjango/django-stubs/issues/579 and https://github.com/astral-sh/ty/issues/1018.

_R = TypeVar("_R")


class PublishableQuerySet(models.QuerySet[_M]):
    def live(self) -> Self:
        return self.filter(live=True)


class UntypedQuerySet(models.QuerySet):  # pyright: ignore[reportMissingTypeArgument]
    pass


class Publishable(models.Model):
    live = models.BooleanField(default=False)
    objects = PublishableQuerySet.as_manager()  # pyright: ignore[reportUnknownVariableType]
    untyped = UntypedQuerySet.as_manager()  # pyright: ignore[reportUnknownVariableType]

    class Meta:
        abstract = True


class Page(Publishable): ...


def as_manager_of_a_generic_queryset_binds_to_the_child() -> None:
    assert_type(Page.objects.get(), Page)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Page.objects.get_queryset(), PublishableQuerySet[Page])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Page.objects.filter().get(), Page)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Page.objects.live(), PublishableQuerySet[Page])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]
    assert_type(Page.untyped.get(), Page)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Page.untyped.all()[0], Page)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]


class SectionQuerySet(models.QuerySet["Section"]):
    def including(self, section: Section) -> Section:
        return section


class Section(models.Model):
    objects = SectionQuerySet.as_manager()

    class Meta:
        abstract = True


class Chapter(Section): ...


def as_manager_of_a_queryset_naming_the_abstract_model_binds_to_the_child() -> None:
    assert_type(Chapter.objects.get(), Chapter)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    assert_type(Chapter.objects.all()[0], Chapter)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    for chapter in Chapter.objects.all():
        assert_type(chapter, Chapter)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    # The queryset's own methods keep the model it names
    assert_type(Chapter.objects.including(Chapter()), Section)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute, type-assertion-failure]


class RowQuerySet(models.QuerySet[_M, _R]): ...


class Row(models.Model):
    objects = RowQuerySet.as_manager()  # pyright: ignore[reportUnknownVariableType]


class RankedQuerySet(models.QuerySet[_M, tuple[_M, int]]): ...


class Ranked(models.Model):
    ranked = RankedQuerySet.as_manager()  # pyright: ignore[reportUnknownVariableType]

    class Meta:
        abstract = True


class Player(Ranked): ...


def as_manager_binds_the_row_type_param_too() -> None:
    assert_type(Row.objects.all().get(), Row)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Player.ranked.all()[0], tuple[Player, int])  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]


class ReportQuerySet(models.QuerySet["Report"]): ...


class Report(models.Model):
    objects = ReportQuerySet.as_manager()

    # `cls.objects` binds to `Self`, so subclasses get their own type back
    @classmethod
    def first_report(cls) -> Self:
        return cls.objects.get()  # pyright: ignore[reportReturnType]  # ty: ignore[invalid-explicit-return]

    @classmethod
    def first_filtered_report(cls) -> Self:
        return cls.objects.filter().get()  # pyright: ignore[reportReturnType]  # ty: ignore[invalid-explicit-return]
