from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteKeyspace(str, Enum):
    KEYSPACES_SERVICE_DELETE_KEYSPACE = "KeyspacesService.DeleteKeyspace"

    __str__ = str.__str__


XAmzTargetDeleteKeyspaceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteKeyspace | str, open_enum_validator(XAmzTargetDeleteKeyspace)
]
