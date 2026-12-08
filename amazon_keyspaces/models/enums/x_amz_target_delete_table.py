from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTable(str, Enum):
    KEYSPACES_SERVICE_DELETE_TABLE = "KeyspacesService.DeleteTable"

    __str__ = str.__str__


XAmzTargetDeleteTableOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTable | str, open_enum_validator(XAmzTargetDeleteTable)
]
