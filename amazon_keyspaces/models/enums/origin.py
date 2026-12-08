from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Origin(str, Enum):
    """The origin or source of this change data capture record."""

    USER = "USER"
    REPLICATION = "REPLICATION"
    TTL = "TTL"

    __str__ = str.__str__


OriginOrStr: TypeAlias = Annotated[Origin | str, open_enum_validator(Origin)]
