from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetShardIterator(str, Enum):
    KEYSPACES_STREAMS_GET_SHARD_ITERATOR = "KeyspacesStreams.GetShardIterator"

    __str__ = str.__str__


XAmzTargetGetShardIteratorOrStr: TypeAlias = Annotated[
    XAmzTargetGetShardIterator | str, open_enum_validator(XAmzTargetGetShardIterator)
]
