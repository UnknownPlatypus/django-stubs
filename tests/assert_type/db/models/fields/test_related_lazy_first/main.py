from __future__ import annotations

from typing import assert_type

from tests.assert_type.db.models.fields.test_related_lazy_first.models import First
from tests.assert_type.db.models.fields.test_related_lazy_second.models import Second
from tests.assert_type.db.models.fields.test_related_lazy_third.models import Fourth, Third


def test_many_to_many_with_lazy_references() -> None:
    from tests.assert_type.db.models.fields.test_related_lazy_third.models import Third_fourths  # pyright: ignore[reportAttributeAccessIssue, reportUnknownVariableType]  # pyrefly: ignore[missing-module-attribute]  # ty: ignore[missing-module-member]

    assert_type(First().thirds.get(), Third)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(First.thirds.through.objects.get(), Second)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(First.thirds.through.objects.get().first, First)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]
    assert_type(First.thirds.through.objects.get().third, Third)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # pyrefly: ignore[assert-type]  # ty: ignore[type-assertion-failure]

    assert_type(Third().fourths.get(), Fourth)  # pyright: ignore[reportAssertTypeFailure, reportUnknownMemberType]  # ty: ignore[type-assertion-failure]
    assert_type(Third.fourths.through.objects.get(), Third_fourths)  # pyright: ignore[reportUnknownMemberType]
