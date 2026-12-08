from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shard_filter import ShardFilter, ShardFilterDict


class GetStreamInput(SdkBaseModel):
    stream_arn: str = Field(alias="streamArn")
    """The Amazon Resource Name (ARN) of the stream for which detailed information is requested. This uniquely
    identifies the specific stream you want to get information about."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of shard objects to return in a single GetStream request. The default value is 100. The
    minimum value is 1 and the maximum value is 100."""

    shard_filter: Optional[ShardFilter] = Field(default=UNSET, alias="shardFilter")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An optional pagination token provided by a previous GetStream operation. If this parameter is specified, the
    response includes only records beyond the token, up to the value specified by MaxResults."""


class GetStreamInputDict(TypedDict):
    stream_arn: str
    max_results: NotRequired[int]
    shard_filter: NotRequired[ShardFilterDict]
    next_token: NotRequired[str]
