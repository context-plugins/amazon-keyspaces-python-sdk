from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_number_range import SequenceNumberRange, SequenceNumberRangeDict


class Shard(SdkBaseModel):
    shard_id: Optional[str] = Field(default=UNSET, alias="shardId")
    """A unique identifier for this shard within the stream."""

    sequence_number_range: Optional[SequenceNumberRange] = Field(default=UNSET, alias="sequenceNumberRange")
    parent_shard_ids: Optional[list[str]] = Field(default=UNSET, alias="parentShardIds")
    """The identifiers of parent shards that this shard evolved from, if this shard was created through resharding."""


class ShardDict(TypedDict):
    shard_id: NotRequired[str]
    sequence_number_range: NotRequired[SequenceNumberRangeDict]
    parent_shard_ids: NotRequired[list[str]]
