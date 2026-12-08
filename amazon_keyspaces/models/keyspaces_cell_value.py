from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel

if TYPE_CHECKING:
    from .keyspaces_cell import KeyspacesCell, KeyspacesCellDict
    from .keyspaces_cell_map_definition import KeyspacesCellMapDefinition, KeyspacesCellMapDefinitionDict


class KeyspacesCellValue(SdkBaseModel):
    """Exactly one member is set."""

    ascii_t: Optional[str] = Field(default=UNSET, alias="asciiT")
    """A value of ASCII text type, containing US-ASCII characters."""

    bigint_t: Optional[str] = Field(default=UNSET, alias="bigintT")
    """A 64-bit signed integer value."""

    blob_t: Optional[str] = Field(default=UNSET, alias="blobT")
    """A binary large object (BLOB) value stored as a Base64-encoded string."""

    bool_t: Optional[bool] = Field(default=UNSET, alias="boolT")
    """A Boolean value, either true or false."""

    counter_t: Optional[str] = Field(default=UNSET, alias="counterT")
    """A distributed counter value that can be incremented and decremented."""

    date_t: Optional[str] = Field(default=UNSET, alias="dateT")
    """A date value without a time component, represented as days since epoch (January 1, 1970)."""

    decimal_t: Optional[str] = Field(default=UNSET, alias="decimalT")
    """A variable-precision decimal number value."""

    double_t: Optional[str] = Field(default=UNSET, alias="doubleT")
    """A 64-bit double-precision floating point value."""

    duration_t: Optional[str] = Field(default=UNSET, alias="durationT")
    """A duration value with nanosecond precision, representing a period of time encoded as 32-bit months, 32-bit days,
    and 64-bit nanoseconds."""

    float_t: Optional[str] = Field(default=UNSET, alias="floatT")
    """A 32-bit single-precision floating point value."""

    inet_t: Optional[str] = Field(default=UNSET, alias="inetT")
    """An IP address value, either IPv4 or IPv6 format."""

    int_t: Optional[str] = Field(default=UNSET, alias="intT")
    """A 32-bit signed integer value."""

    list_t: Optional[list[KeyspacesCell]] = Field(default=UNSET, alias="listT")
    """An ordered collection of elements that can contain duplicate values."""

    map_t: Optional[list[KeyspacesCellMapDefinition]] = Field(default=UNSET, alias="mapT")
    """A collection of key-value pairs where each key is unique."""

    set_t: Optional[list[KeyspacesCell]] = Field(default=UNSET, alias="setT")
    """An unordered collection of unique elements."""

    smallint_t: Optional[str] = Field(default=UNSET, alias="smallintT")
    """A 16-bit signed integer value."""

    text_t: Optional[str] = Field(default=UNSET, alias="textT")
    """A UTF-8 encoded string value."""

    time_t: Optional[str] = Field(default=UNSET, alias="timeT")
    """A time value without a date component, with nanosecond precision."""

    timestamp_t: Optional[str] = Field(default=UNSET, alias="timestampT")
    """A timestamp value representing date and time with millisecond precision."""

    timeuuid_t: Optional[str] = Field(default=UNSET, alias="timeuuidT")
    """A universally unique identifier (UUID) that includes a timestamp component, ensuring both uniqueness and time
    ordering."""

    tinyint_t: Optional[str] = Field(default=UNSET, alias="tinyintT")
    """An 8-bit signed integer value."""

    tuple_t: Optional[list[KeyspacesCell]] = Field(default=UNSET, alias="tupleT")
    """A fixed-length ordered list of elements, where each element can be of a different data type."""

    uuid_t: Optional[str] = Field(default=UNSET, alias="uuidT")
    """A universally unique identifier (UUID) value."""

    varchar_t: Optional[str] = Field(default=UNSET, alias="varcharT")
    """A UTF-8 encoded string value, functionally equivalent to text type."""

    varint_t: Optional[str] = Field(default=UNSET, alias="varintT")
    """An integer value within the +/-10^38 range."""

    udt_t: Optional[dict[str, KeyspacesCell]] = Field(default=UNSET, alias="udtT")
    """A user-defined type (UDT) value consisting of named fields, each with its own data type."""


class KeyspacesCellValueDict(TypedDict):
    ascii_t: NotRequired[str]
    bigint_t: NotRequired[str]
    blob_t: NotRequired[str]
    bool_t: NotRequired[bool]
    counter_t: NotRequired[str]
    date_t: NotRequired[str]
    decimal_t: NotRequired[str]
    double_t: NotRequired[str]
    duration_t: NotRequired[str]
    float_t: NotRequired[str]
    inet_t: NotRequired[str]
    int_t: NotRequired[str]
    list_t: NotRequired[list[KeyspacesCellDict]]
    map_t: NotRequired[list[KeyspacesCellMapDefinitionDict]]
    set_t: NotRequired[list[KeyspacesCellDict]]
    smallint_t: NotRequired[str]
    text_t: NotRequired[str]
    time_t: NotRequired[str]
    timestamp_t: NotRequired[str]
    timeuuid_t: NotRequired[str]
    tinyint_t: NotRequired[str]
    tuple_t: NotRequired[list[KeyspacesCellDict]]
    uuid_t: NotRequired[str]
    varchar_t: NotRequired[str]
    varint_t: NotRequired[str]
    udt_t: NotRequired[dict[str, KeyspacesCellDict]]
