from __future__ import annotations

from typing import assert_type

from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import RangeOperators
from django.db.models import Deferrable

constraint = ExclusionConstraint(
    name="exclude_overlapping_reservations",
    expressions=[("timespan", RangeOperators.OVERLAPS), ("room", RangeOperators.EQUAL)],
    deferrable=Deferrable.DEFERRED,
    include=["cancelled"],
)
assert_type(constraint.deferrable, Deferrable | None)
assert_type(constraint.include, tuple[str, ...])
