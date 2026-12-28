from __future__ import annotations

from typing import assert_type

from django.db import models


class MyModel(models.Model):
    pass


class MyModelExplicitPK(models.Model):
    id = models.AutoField(primary_key=True)


def autofield_can_be_set_to_none() -> None:
    m = MyModel()
    m.id = 3  # pyright: ignore[reportAttributeAccessIssue]
    m.id = None  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]
    m2 = MyModel(id=None)
    MyModel.objects.create(id=None)
    MyModel.objects.all().update(id=None)  # Should give an error since there's a not-null constraint

    def foo(a: int) -> bool:
        return True

    m2 = MyModel()
    foo(m2.id)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownArgumentType, reportUnknownMemberType]

    # At runtime, this would be an error, unless m.save() was called to populate the `id` field.
    # but the plugin cannot catch this.
    foo(m.id)  # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]

    exp = MyModelExplicitPK()
    exp.id = 3
    exp.id = None


class Inventory(models.Model):
    parent = models.ForeignKey("self", on_delete=models.SET_NULL, null=True)


def nullable_self_foreign_key() -> None:
    parent = Inventory()
    core = Inventory(parent_id=parent.id)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownArgumentType, reportUnknownMemberType]
    assert_type(core.parent_id, int | None)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]  # ty: ignore[type-assertion-failure]
    assert_type(core.parent, Inventory | None)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    Inventory(parent=None)
    Inventory(parent_id=None)
