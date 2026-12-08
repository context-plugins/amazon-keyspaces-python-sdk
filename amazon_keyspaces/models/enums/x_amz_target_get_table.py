from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTable(str, Enum):
    KEYSPACES_SERVICE_GET_TABLE = "KeyspacesService.GetTable"

    __str__ = str.__str__


XAmzTargetGetTableOrStr: TypeAlias = Annotated[XAmzTargetGetTable | str, open_enum_validator(XAmzTargetGetTable)]
