from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetShardIteratorOutput(SdkBaseModel):
    shard_iterator: Optional[str] = Field(default=UNSET, alias="shardIterator")
    """The unique identifier for the shard iterator. This value is used in the GetRecords operation to retrieve data
    records from the specified shard. Each shard iterator expires 15 minutes after it is returned to the requester."""


class GetShardIteratorOutputDict(TypedDict):
    shard_iterator: NotRequired[str]
