from __future__ import annotations

from typing import assert_type

from django.db.models import Manager, QuerySet

from tests.assert_type.db.models.fields.test_related_renamed_import.models import MyModel, Through
from tests.assert_type.db.models.fields.test_related_renamed_import_other.models import Other


def test_m2m_related_managers_supports_renamed_imports() -> None:
    from tests.assert_type.db.models.fields.test_related_renamed_import.models import MyModel_m2m_1  # pyright: ignore[reportAttributeAccessIssue, reportUnknownVariableType]  # pyrefly: ignore[missing-module-attribute]  # ty: ignore[missing-module-member]

    assert_type(MyModel.m2m_1.through.objects, Manager[MyModel_m2m_1, QuerySet[MyModel_m2m_1, MyModel_m2m_1]])  # pyright: ignore[reportAssertTypeFailure]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(Other.auto_through.through.objects, Manager[MyModel_m2m_1, QuerySet[MyModel_m2m_1, MyModel_m2m_1]])  # pyright: ignore[reportArgumentType, reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, bad-argument-type, missing-attribute]  # ty: ignore[invalid-attribute-access, missing-attribute, type-assertion-failure]
    assert_type(MyModel.m2m_2.through.objects, Manager[Through, QuerySet[Through, Through]])
    assert_type(Other.custom_through.through.objects, Manager[Through, QuerySet[Through, Through]])  # pyright: ignore[reportArgumentType, reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, bad-argument-type, missing-attribute]  # ty: ignore[invalid-attribute-access, missing-attribute, type-assertion-failure]
