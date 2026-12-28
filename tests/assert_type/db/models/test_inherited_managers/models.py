from __future__ import annotations

from typing import assert_type

from django.db import models


class AbstractPerson(models.Model):
    abstract_persons = models.Manager["AbstractPerson"]()  # pyrefly: ignore[not-a-type]


class PublishedBookManager(models.Manager["Book"]):
    pass


class AnnotatedBookManager(models.Manager["Book"]):
    pass


class Book(models.Model):
    title = models.CharField(max_length=50)
    published_objects = PublishedBookManager()
    annotated_objects = AnnotatedBookManager()


def managers_that_defined_on_other_models_do_not_influence() -> None:
    assert_type(  # pyrefly: ignore[assert-type]
        AbstractPerson.abstract_persons, models.Manager[AbstractPerson, models.QuerySet[AbstractPerson, AbstractPerson]]
    )
    assert_type(Book.published_objects, PublishedBookManager)
    Book.published_objects.create(title="hello")
    assert_type(Book.annotated_objects, AnnotatedBookManager)
    Book.annotated_objects.create(title="hello")


class CustomManager1(models.Manager["AbstractBase1"]):
    pass


class AbstractBase1(models.Model):
    name = models.CharField(max_length=50)
    manager1 = CustomManager1()

    class Meta:
        abstract = True


class CustomManager2(models.Manager["AbstractBase2"]):
    pass


class AbstractBase2(models.Model):
    value = models.CharField(max_length=50)
    restricted = CustomManager2()

    class Meta:
        abstract = True


class Child(AbstractBase1, AbstractBase2):  # pyright: ignore[reportIncompatibleVariableOverride]
    pass


def managers_inherited_from_abstract_classes_multiple_inheritance() -> None:
    assert_type(Child.manager1, CustomManager1)
    assert_type(Child.restricted, CustomManager2)
    assert_type(AbstractBase1.manager1, CustomManager1)
    assert_type(AbstractBase2.restricted, CustomManager2)
