from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stream_status import StreamStatusOrStr
from .enums.stream_view_type import StreamViewTypeOrStr
from .shard import Shard, ShardDict


class GetStreamOutput(SdkBaseModel):
    stream_arn: str = Field(alias="streamArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the stream within Amazon Keyspaces. This ARN can be used
    in other API operations to reference this specific stream."""

    stream_label: str = Field(alias="streamLabel")
    """A timestamp that serves as a unique identifier for this stream, used for debugging and monitoring purposes. The
    stream label represents the point in time when the stream was created."""

    stream_status: StreamStatusOrStr = Field(alias="streamStatus")
    """The current status of the stream. Values can be ENABLING, ENABLED, DISABLING, or DISABLED. Operations on the
    stream depend on its current status."""

    stream_view_type: StreamViewTypeOrStr = Field(alias="streamViewType")
    """The format of the data records in this stream. Currently, this can be one of the following options:
    NEW_AND_OLD_IMAGES - both versions of the row, before and after the change. This is the default. NEW_IMAGE - the
    version of the row after the change. OLD_IMAGE - the version of the row before the change. KEYS_ONLY - the partition
    and clustering keys of the row that was changed."""

    creation_request_date_time: RFC3339DateTime = Field(alias="creationRequestDateTime")
    """The date and time when the request to create this stream was issued. The value is represented in ISO 8601
    format."""

    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace containing the table associated with this stream. The keyspace name is part of the
    table's hierarchical identifier in Amazon Keyspaces."""

    table_name: str = Field(alias="tableName")
    """The name of the table associated with this stream. The stream captures changes to rows in this Amazon Keyspaces
    table."""

    shards: Optional[list[Shard]] = UNSET
    """An array of shard objects associated with this stream. Each shard contains a subset of the stream's data records
    and has its own unique identifier. The collection of shards represents the complete stream data."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in a subsequent GetStream request. This token is returned if the response
    contains more shards than can be returned in a single response."""


class GetStreamOutputDict(TypedDict):
    stream_arn: str
    stream_label: str
    stream_status: StreamStatusOrStr
    stream_view_type: StreamViewTypeOrStr
    creation_request_date_time: RFC3339DateTime
    keyspace_name: str
    table_name: str
    shards: NotRequired[list[ShardDict]]
    next_token: NotRequired[str]
