from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamViewType(str, Enum):
    """The format of the data records in this stream. Currently, this can be one of the following options:
    NEW_AND_OLD_IMAGES - both versions of the row, before and after the change. This is the default. NEW_IMAGE - the
    version of the row after the change. OLD_IMAGE - the version of the row before the change. KEYS_ONLY - the partition
    and clustering keys of the row that was changed."""

    NEW_IMAGE = "NEW_IMAGE"
    OLD_IMAGE = "OLD_IMAGE"
    NEW_AND_OLD_IMAGES = "NEW_AND_OLD_IMAGES"
    KEYS_ONLY = "KEYS_ONLY"

    __str__ = str.__str__


StreamViewTypeOrStr: TypeAlias = Annotated[StreamViewType | str, open_enum_validator(StreamViewType)]
