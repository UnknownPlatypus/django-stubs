from __future__ import annotations

from typing import assert_type

from django.db import models


class School(models.Model):
    pass


class Address(models.Model):
    pass


class Student(models.Model):
    school = models.ForeignKey["School", "School"](to="School", on_delete=models.CASCADE)  # pyrefly: ignore[not-a-type]
    address = models.OneToOneField["Address", "Address"](to="Address", on_delete=models.CASCADE)  # pyrefly: ignore[not-a-type]


def test_related_fields_with_two_generic_parameters() -> None:
    assert_type(Student().school, School)
    assert_type(Student().address, Address)
    s = Student()
    s.school = School()
    s.address = Address()
