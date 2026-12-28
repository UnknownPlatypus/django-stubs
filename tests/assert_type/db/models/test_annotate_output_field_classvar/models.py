from __future__ import annotations

import datetime
from typing import assert_type

from django.db import models
from django.db.models import Count, Exists, OuterRef
from django.db.models.functions import Length, Now, Right, TruncDate, TruncTime


class User(models.Model):
    username = models.CharField(max_length=100)
    created_at = models.DateTimeField()


def annotate_resolves_output_field_type_from_classvar() -> None:
    # Count has output_field: ClassVar[IntegerField] → int
    user_count = User.objects.annotate(user_count=Count("id")).get().user_count  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(user_count, int)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Exists has output_field: ClassVar[BooleanField] → bool
    has_users = User.objects.annotate(has_users=Exists(User.objects.filter(pk=OuterRef("pk")))).get().has_users  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(has_users, bool)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Length has output_field: ClassVar[IntegerField] → int
    name_len = User.objects.annotate(name_len=Length("username")).get().name_len  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(name_len, int)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Now has output_field: ClassVar[DateTimeField] → datetime
    current_time = User.objects.annotate(current_time=Now()).get().current_time  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(current_time, datetime.datetime)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # Right (inherits from Left) has output_field: ClassVar[CharField] → str
    suffix = User.objects.annotate(suffix=Right("username", 3)).get().suffix  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(suffix, str)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # TruncDate has output_field: ClassVar[DateField] → date
    created_date = User.objects.annotate(created_date=TruncDate("created_at")).get().created_date  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(created_date, datetime.date)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    # TruncTime has output_field: ClassVar[TimeField] → time
    created_time = User.objects.annotate(created_time=TruncTime("created_at")).get().created_time  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownVariableType]  # ty: ignore[missing-attribute]
    assert_type(created_time, datetime.time)  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
