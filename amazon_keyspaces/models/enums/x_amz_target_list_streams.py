from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStreams(str, Enum):
    KEYSPACES_STREAMS_LIST_STREAMS = "KeyspacesStreams.ListStreams"

    __str__ = str.__str__


XAmzTargetListStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetListStreams | str, open_enum_validator(XAmzTargetListStreams)
]
