from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamStatus(str, Enum):
    """The current status of the stream. Values can be ENABLING, ENABLED, DISABLING, or DISABLED. Operations on the
    stream depend on its current status."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StreamStatusOrStr: TypeAlias = Annotated[StreamStatus | str, open_enum_validator(StreamStatus)]
