from __future__ import annotations

from typing import Annotated, NotRequired, TypedDict, assert_type

from django.db import models
from typing_extensions import TypeVar


class Blog(models.Model):
    text = models.CharField(max_length=100)


# The ordinary `Annotated` shapes must stay exactly where they were. This case passes
# with and without the guard, which is the point: the guard must not intercept them.
def annotated_ordinary_shapes_are_unchanged() -> None:
    class Meta:
        pass

    T = TypeVar("T")

    plain: Annotated[int, Meta] = 1
    listed: Annotated[list[str], Meta] = []
    nested: Annotated[Annotated[int, Meta], Meta] = 1

    def identity(v: Annotated[T, Meta]) -> T:  # pyright: ignore[reportUnusedFunction]
        return v

    assert_type(plain, int)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]
    assert_type(listed, list[str])
    assert_type(nested, int)  # pyright: ignore[reportAssertTypeFailure]  # ty: ignore[type-assertion-failure]


class State(TypedDict):
    items: Annotated[Blog, NotRequired[str]]


# mypy accepts a TypedDict item modifier in the metadata position, where it means
# nothing. The plugin must ignore it rather than assert it cannot happen: a strict
# assertion here would turn accepted code into an INTERNAL ERROR.
def annotated_typeddict_modifier_as_metadata_is_ignored() -> None:
    def f(state: State) -> None:  # pyright: ignore[reportUnusedFunction]
        assert_type(state["items"], Blog)
