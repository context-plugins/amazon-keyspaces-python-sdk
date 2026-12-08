from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRecordsInput(SdkBaseModel):
    shard_iterator: str = Field(alias="shardIterator")
    """The unique identifier of the shard iterator. A shard iterator specifies the position in the shard from which you
    want to start reading data records sequentially. You obtain this value by calling the GetShardIterator operation.
    Each shard iterator is valid for 15 minutes after creation."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of records to return in a single GetRecords request. The default value is 100. You can specify
    a limit between 1 and 1000, but the actual number returned might be less than the specified maximum if the size of
    the data for the returned records exceeds the internal size limit."""


class GetRecordsInputDict(TypedDict):
    shard_iterator: str
    max_results: NotRequired[int]
