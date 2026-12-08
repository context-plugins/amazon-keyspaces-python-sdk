from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.shard_iterator_type import ShardIteratorTypeOrStr


class GetShardIteratorInput(SdkBaseModel):
    stream_arn: str = Field(alias="streamArn")
    """The Amazon Resource Name (ARN) of the stream for which to get the shard iterator. The ARN uniquely identifies the
    stream within Amazon Keyspaces."""

    shard_id: str = Field(alias="shardId")
    """The identifier of the shard within the stream. The shard ID uniquely identifies a subset of the stream's data
    records that you want to access."""

    shard_iterator_type: ShardIteratorTypeOrStr = Field(alias="shardIteratorType")
    """Determines how the shard iterator is positioned. Must be one of the following: TRIM_HORIZON - Start reading at
    the last untrimmed record in the shard, which is the oldest data record in the shard. AT_SEQUENCE_NUMBER - Start
    reading exactly from the specified sequence number. AFTER_SEQUENCE_NUMBER - Start reading right after the specified
    sequence number. LATEST - Start reading just after the most recent record in the shard, so that you always read the
    most recent data."""

    sequence_number: Optional[str] = Field(default=UNSET, alias="sequenceNumber")
    """The sequence number of the data record in the shard from which to start reading. Required if ShardIteratorType is
    AT_SEQUENCE_NUMBER or AFTER_SEQUENCE_NUMBER. This parameter is ignored for other iterator types."""


class GetShardIteratorInputDict(TypedDict):
    stream_arn: str
    shard_id: str
    shard_iterator_type: ShardIteratorTypeOrStr
    sequence_number: NotRequired[str]
