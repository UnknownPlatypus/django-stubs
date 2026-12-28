from __future__ import annotations

from typing import Any, assert_type

from django.contrib.auth.models import Group, User
from django.db.models import F, Prefetch


def prefetch_related_and_annotate() -> None:
    user = (
        User.objects.annotate(annotated_user=F("username"))
        .prefetch_related(Prefetch("groups", Group.objects.all(), to_attr="to_attr_groups"))
        .get()
    )
    assert_type(user.annotated_user, Any)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]
    assert_type(user.to_attr_groups, list[Group])  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[missing-attribute, type-assertion-failure]
