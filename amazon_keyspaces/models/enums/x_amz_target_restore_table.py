from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreTable(str, Enum):
    KEYSPACES_SERVICE_RESTORE_TABLE = "KeyspacesService.RestoreTable"

    __str__ = str.__str__


XAmzTargetRestoreTableOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreTable | str, open_enum_validator(XAmzTargetRestoreTable)
]
