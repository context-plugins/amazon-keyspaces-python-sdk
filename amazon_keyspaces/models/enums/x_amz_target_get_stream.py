from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStream(str, Enum):
    KEYSPACES_STREAMS_GET_STREAM = "KeyspacesStreams.GetStream"

    __str__ = str.__str__


XAmzTargetGetStreamOrStr: TypeAlias = Annotated[XAmzTargetGetStream | str, open_enum_validator(XAmzTargetGetStream)]
