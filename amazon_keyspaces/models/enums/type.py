from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of shard filter to use, which determines how the shardId parameter is interpreted."""

    CHILD_SHARDS = "CHILD_SHARDS"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
