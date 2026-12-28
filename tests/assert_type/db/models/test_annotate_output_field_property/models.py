from __future__ import annotations

from typing import Any, assert_type

from django.contrib.postgres.aggregates import ArrayAgg
from django.contrib.postgres.expressions import ArraySubquery
from django.db import models


class User(models.Model):
    username = models.CharField(max_length=100)


def annotate_resolves_output_field_from_property() -> None:
    # ArrayAgg has output_field as @property → ArrayField → list[Any]
    usernames = User.objects.annotate(usernames=ArrayAgg("username")).get().usernames  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(usernames, list[Any])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # ArraySubquery has output_field as @cached_property → ArrayField → list[Any]
    sub_ids = User.objects.annotate(sub_ids=ArraySubquery(User.objects.values("id"))).get().sub_ids  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(sub_ids, list[Any])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
