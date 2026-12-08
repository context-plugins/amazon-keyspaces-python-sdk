from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IteratorPosition(str, Enum):
    """Indicates the current iterator's position within the shard. The possible values are: AT_TIP - No more records are
    currently available. BEHIND_TIP - Additional records may be available. Stream progresses in absence of customer
    records. BEHIND_TIP with an empty changeRecords list indicates the stream is progressing but no customer records are
    available at this position. Continue polling normally."""

    AT_TIP = "AT_TIP"
    BEHIND_TIP = "BEHIND_TIP"

    __str__ = str.__str__


IteratorPositionOrStr: TypeAlias = Annotated[IteratorPosition | str, open_enum_validator(IteratorPosition)]
