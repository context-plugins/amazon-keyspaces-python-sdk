from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Stream(SdkBaseModel):
    stream_arn: str = Field(alias="streamArn")
    """The Amazon Resource Name (ARN) that uniquely identifies this stream."""

    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace containing the table associated with this stream."""

    table_name: str = Field(alias="tableName")
    """The name of the table associated with this stream."""

    stream_label: str = Field(alias="streamLabel")
    """A unique identifier for this stream that can be used in stream operations."""


class StreamDict(TypedDict):
    stream_arn: str
    keyspace_name: str
    table_name: str
    stream_label: str
