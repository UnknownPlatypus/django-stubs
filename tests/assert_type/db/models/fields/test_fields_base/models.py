from __future__ import annotations

import datetime
import decimal
import uuid
from decimal import Decimal
from typing import TYPE_CHECKING, Any, NewType, Protocol, assert_type, cast

from django.contrib.postgres import fields as pg_fields
from django.db import models
from django.db.models import F, Value
from django.db.models.fields import CharField
from psycopg2.extras import DateTimeTZRange
from typing_extensions import TypeVar, override

if TYPE_CHECKING:
    from django.db.models.fields import _FieldDescriptor


class Booking(models.Model):
    id = models.AutoField(primary_key=True)
    time_range = pg_fields.DateTimeRangeField(null=False)
    some_decimal = models.DecimalField(max_digits=10, decimal_places=5)


def test_model_field_classes_from_existing_locations() -> None:
    booking = Booking()
    assert_type(booking.id, int)
    assert_type(booking.time_range, DateTimeTZRange)
    assert_type(booking.some_decimal, Decimal)


def clearing_an_auto_field_primary_key_is_allowed() -> None:
    Booking().id = None


class NoPrimaryKey(models.Model):
    pass


def test_add_id_field_if_no_primary_key_defined() -> None:
    assert_type(NoPrimaryKey().id, int)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]


class CustomPrimaryKey(models.Model):
    my_pk = models.IntegerField(primary_key=True)


def test_do_not_add_id_if_field_with_primary_key_True_defined() -> None:
    assert_type(CustomPrimaryKey().my_pk, int)
    CustomPrimaryKey().id  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]


def clearing_a_custom_primary_key_is_an_error() -> None:
    CustomPrimaryKey().my_pk = None  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]  # pyrefly: ignore[bad-argument-type]


class MyModel(models.Model):
    nulltext = models.CharField(max_length=1, blank=True, null=True)


def blank_and_null_char_field_allows_none() -> None:
    MyModel(nulltext="")
    MyModel(nulltext=None)
    MyModel().nulltext = None
    assert_type(MyModel().nulltext, str | None)


class NotNullText(models.Model):
    notnulltext = models.CharField(max_length=1, blank=True, null=False)


def blank_and_not_null_charfield_does_not_allow_none() -> None:
    NotNullText(notnulltext=None)  # type: ignore[misc]
    NotNullText(notnulltext="")
    NotNullText().notnulltext = None  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]  # pyrefly: ignore[bad-argument-type]
    assert_type(NotNullText().notnulltext, str)


class MyUser(models.Model):
    name = models.CharField(max_length=100)


def if_field_called_on_class_return_field_itself() -> None:
    assert_type(MyUser.name.field, CharField[str | int, str])


class ExplicitContact(models.Model):
    name: models.CharField[str, str] = models.CharField(max_length=200)
    code = models.CharField[str, str](max_length=20)
    permissive: models.CharField[Any, str] = models.CharField(max_length=200)


# `_FieldDescriptor` only exists in the stubs, and Django imports this module.
if TYPE_CHECKING:

    def if_field_called_on_class_return_a_field_descriptor() -> None:
        assert_type(MyUser.name, _FieldDescriptor[CharField[str | int, str]])
        assert_type(ExplicitContact.name, _FieldDescriptor[models.CharField[str, str]])
        assert_type(ExplicitContact.code, _FieldDescriptor[models.CharField[str, str]])
        assert_type(ExplicitContact.permissive, _FieldDescriptor[models.CharField[Any, str]])


def explicit_type_arguments_fix_the_field_set_type(contact: ExplicitContact) -> None:
    contact.name = 123  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-assignment]
    contact.code = 123  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-assignment]
    contact.permissive = 123


class Counter(models.Model):
    count = models.IntegerField()
    optional_count = models.IntegerField(null=True)

    def bump(self) -> None:
        self.count = F("count") + 1
        self.optional_count = Value(1)


class SpecialCounter(Counter):
    @override
    def bump(self) -> None:
        self.count = F("count") + 1


_CounterT = TypeVar("_CounterT", bound=Counter)


def bump_any(counter: _CounterT) -> _CounterT:
    counter.count = F("count") + 1
    return counter


# pyright widens an unannotated attribute with every write in its class, here the expressions in `bump`:
# https://github.com/typeddjango/django-stubs/issues/579
def expression_writes_in_methods_keep_the_field_types(counter: Counter, special: SpecialCounter) -> None:
    assert_type(counter.count, int)  # pyright: ignore[reportAssertTypeFailure]
    assert_type(counter.optional_count, int | None)  # pyright: ignore[reportAssertTypeFailure]
    assert_type(special.count, int)  # pyright: ignore[reportAssertTypeFailure]


class HasName(Protocol):
    name: str


class ReadOnlyName(Protocol):
    @property
    def name(self) -> str: ...


class AnyName(Protocol):
    name: object


def accept_name(value: HasName) -> None: ...
def accept_read_only_name(value: ReadOnlyName) -> None: ...
def accept_any_name(value: AnyName) -> None: ...


class NamedBase(models.Model):
    name = models.TextField()

    class Meta:
        abstract = True


class Contact(NamedBase):
    name = models.CharField(max_length=200)


class NumberedName(models.Model):
    name = models.IntegerField()


# pyright matches a protocol against the field, not what an instance reads:
# https://github.com/typeddjango/django-stubs/issues/579
def models_match_protocols_through_their_field_types(base: NamedBase) -> None:
    accept_name(Contact())  # pyright: ignore[reportArgumentType]
    accept_read_only_name(Contact())  # pyright: ignore[reportArgumentType]
    accept_name(base)  # pyright: ignore[reportArgumentType]
    accept_any_name(Contact())  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-argument-type]
    accept_name(NumberedName())  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-argument-type]


def flag() -> bool:
    return False


class UnionRecord(models.Model):
    name = models.CharField[str, str](max_length=20) if flag() else models.TextField[str, str]()
    different = models.CharField[str, str](max_length=20) if flag() else models.IntegerField[int, int]()


# pyright has no Django support: https://github.com/typeddjango/django-stubs/issues/579
# pyrefly reads these fields as plain descriptors, so it rejects any write to their union:
# https://github.com/pyrefly-org/pyrefly/issues/5900
def a_conditional_field_takes_writes_every_branch_accepts(record: UnionRecord) -> None:
    assert_type(record.name, str)
    assert_type(record.different, str | int)
    record.name = "hello"  # pyrefly: ignore[bad-assignment]
    record.name = object()  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    # mypy accepts a write that only one branch accepts, it unions their set types
    record.different = "hello"  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    record.different = 1  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    accept_name(record)  # pyright: ignore[reportArgumentType]  # pyrefly: ignore[bad-argument-type]


class AuthMixin(models.Model):
    username = models.CharField(max_length=100)

    class Meta:
        abstract = True


class MixinModel(AuthMixin, models.Model):
    pass


def fields_inside_mixins_used_in_model_subclasses_resolved_as_primitives() -> None:
    assert_type(MixinModel().username, str)


Year = NewType("Year", int)


class Book(models.Model):
    published = cast("models.Field[Year, Year]", models.IntegerField())


def can_narrow_field_type() -> None:
    book = Book()
    assert_type(book.published, Year)
    book.published = 2006  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-argument-type]  # ty: ignore[invalid-assignment]
    book.published = Year(2006)
    assert_type(book.published, Year)

    def accepts_int(arg: int) -> None: ...

    accepts_int(book.published)


class EncodedMessage(models.Model):
    message = models.BinaryField()


def test_binary_field_return_types() -> None:
    obj = EncodedMessage(message=b"\x010")
    assert_type(obj.message, bytes | memoryview)


class BigAuto(models.Model):
    id = models.BigAutoField(primary_key=True)


def clearing_a_big_auto_field_primary_key_is_allowed() -> None:
    BigAuto().id = None


def reading_a_big_auto_field_primary_key_stays_int() -> None:
    assert_type(BigAuto().id, int)


class SmallAuto(models.Model):
    small = models.SmallAutoField(primary_key=True)


def test_small_auto_field_class_presents_as_int() -> None:
    obj = SmallAuto()
    assert_type(obj.small, int)


def clearing_a_small_auto_field_primary_key_is_allowed() -> None:
    SmallAuto().small = None


class RenamedField(models.Model):
    modelname = models.IntegerField(name="fieldname", choices=((1, "One"),))


def test_ignores_renamed_field() -> None:
    # Ref: https://github.com/typeddjango/django-stubs/issues/1261
    # Django modifies the model so it doesn't have 'modelname', but we don't follow
    # along. But the 'name=' argument to a field isn't a documented feature.
    instance = RenamedField()
    assert_type(instance.modelname, int)
    instance.fieldname  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]
    instance.modelname = 1
    instance.fieldname = 1  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]


class AllFields(models.Model):
    id = models.AutoField(primary_key=True)

    # Integer-family
    integer = models.IntegerField()
    small_int = models.SmallIntegerField()
    big_int = models.BigIntegerField()
    pos_int = models.PositiveIntegerField()
    pos_small_int = models.PositiveSmallIntegerField()
    pos_big_int = models.PositiveBigIntegerField()
    null_integer = models.IntegerField(null=True)
    null_small_int = models.SmallIntegerField(null=True)
    null_big_int = models.BigIntegerField(null=True)
    null_pos_int = models.PositiveIntegerField(null=True)
    null_pos_small_int = models.PositiveSmallIntegerField(null=True)
    null_pos_big_int = models.PositiveBigIntegerField(null=True)

    # Float / Decimal
    flt = models.FloatField()
    null_flt = models.FloatField(null=True)
    dec = models.DecimalField(max_digits=10, decimal_places=5)
    null_dec = models.DecimalField(max_digits=10, decimal_places=5, null=True)

    # Char-family
    name = models.CharField(max_length=255)
    null_name = models.CharField(max_length=255, null=True)
    slug = models.SlugField(max_length=255)
    null_slug = models.SlugField(max_length=255, null=True)
    text = models.TextField()
    null_text = models.TextField(null=True)
    csv_int = models.CommaSeparatedIntegerField(max_length=255)
    null_csv_int = models.CommaSeparatedIntegerField(max_length=255, null=True)
    email = models.EmailField()
    null_email = models.EmailField(null=True)
    url = models.URLField()
    null_url = models.URLField(null=True)

    # Boolean
    flag = models.BooleanField()
    null_flag = models.BooleanField(null=True)

    # IP addresses
    ip = models.IPAddressField()
    null_ip = models.IPAddressField(null=True)
    gen_ip = models.GenericIPAddressField()
    null_gen_ip = models.GenericIPAddressField(null=True)

    # Date / time / duration
    day = models.DateField()
    null_day = models.DateField(null=True)
    moment = models.DateTimeField()
    null_moment = models.DateTimeField(null=True)
    clock = models.TimeField()
    null_clock = models.TimeField(null=True)
    duration = models.DurationField()
    null_duration = models.DurationField(null=True)

    # UUID
    uid = models.UUIDField()
    null_uid = models.UUIDField(null=True)

    # Binary
    blob = models.BinaryField()
    null_blob = models.BinaryField(null=True)

    # JSON / FilePath
    payload = models.JSONField()
    null_payload = models.JSONField(null=True)
    payload_with_db_default = models.JSONField(default=dict, db_default={})
    path = models.FilePathField()
    null_path = models.FilePathField(null=True)


def every_builtin_field_reads_null_true_as_optional() -> None:
    instance = AllFields()
    assert_type(instance.id, int)

    assert_type(instance.integer, int)
    assert_type(instance.null_integer, int | None)
    assert_type(instance.small_int, int)
    assert_type(instance.null_small_int, int | None)
    assert_type(instance.big_int, int)
    assert_type(instance.null_big_int, int | None)
    assert_type(instance.pos_int, int)
    assert_type(instance.null_pos_int, int | None)
    assert_type(instance.pos_small_int, int)
    assert_type(instance.null_pos_small_int, int | None)
    assert_type(instance.pos_big_int, int)
    assert_type(instance.null_pos_big_int, int | None)

    assert_type(instance.flt, float)
    assert_type(instance.null_flt, float | None)
    assert_type(instance.dec, decimal.Decimal)
    assert_type(instance.null_dec, decimal.Decimal | None)

    assert_type(instance.name, str)
    assert_type(instance.null_name, str | None)
    assert_type(instance.slug, str)
    assert_type(instance.null_slug, str | None)
    assert_type(instance.text, str)
    assert_type(instance.null_text, str | None)
    assert_type(instance.csv_int, str)
    assert_type(instance.null_csv_int, str | None)
    assert_type(instance.email, str)
    assert_type(instance.null_email, str | None)
    assert_type(instance.url, str)
    assert_type(instance.null_url, str | None)

    assert_type(instance.flag, bool)
    assert_type(instance.null_flag, bool | None)

    assert_type(instance.ip, str)
    assert_type(instance.null_ip, str | None)
    assert_type(instance.gen_ip, str)
    assert_type(instance.null_gen_ip, str | None)

    assert_type(instance.day, datetime.date)
    assert_type(instance.null_day, datetime.date | None)
    assert_type(instance.moment, datetime.datetime)
    assert_type(instance.null_moment, datetime.datetime | None)
    assert_type(instance.clock, datetime.time)
    assert_type(instance.null_clock, datetime.time | None)
    assert_type(instance.duration, datetime.timedelta)
    assert_type(instance.null_duration, datetime.timedelta | None)

    assert_type(instance.uid, uuid.UUID)
    assert_type(instance.null_uid, uuid.UUID | None)

    assert_type(instance.blob, bytes | memoryview)
    assert_type(instance.null_blob, bytes | memoryview | None)

    assert_type(instance.path, str)
    assert_type(instance.null_path, str | None)

    assert_type(instance.payload, Any)
    assert_type(instance.null_payload, Any | None)
    assert_type(instance.payload_with_db_default, Any)


def binary_and_duration_fields_restrict_their_set_type() -> None:
    instance = AllFields()
    instance.blob = bytearray(b"\x01")
    instance.blob = "text"  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]  # pyrefly: ignore[bad-argument-type]
    instance.duration = datetime.timedelta(days=1)
    instance.duration = 1  # type: ignore[assignment]  # pyright: ignore[reportAttributeAccessIssue]  # ty: ignore[invalid-assignment]  # pyrefly: ignore[bad-argument-type]


def if_field_called_on_class_keeps_null_in_its_type() -> None:
    assert_type(AllFields.null_name.field, CharField[str | int | None, str | None])
