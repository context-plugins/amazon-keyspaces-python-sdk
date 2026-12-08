from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTable(str, Enum):
    KEYSPACES_SERVICE_UPDATE_TABLE = "KeyspacesService.UpdateTable"

    __str__ = str.__str__


XAmzTargetUpdateTableOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTable | str, open_enum_validator(XAmzTargetUpdateTable)
]
