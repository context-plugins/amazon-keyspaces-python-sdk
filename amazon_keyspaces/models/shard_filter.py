from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class ShardFilter(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of shard filter to use, which determines how the shardId parameter is interpreted."""

    shard_id: Optional[str] = Field(default=UNSET, alias="shardId")
    """The identifier of a specific shard used to filter results based on the specified filter type."""


class ShardFilterDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    shard_id: NotRequired[str]
