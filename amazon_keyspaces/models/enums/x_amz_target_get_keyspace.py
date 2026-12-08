from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKeyspace(str, Enum):
    KEYSPACES_SERVICE_GET_KEYSPACE = "KeyspacesService.GetKeyspace"

    __str__ = str.__str__


XAmzTargetGetKeyspaceOrStr: TypeAlias = Annotated[
    XAmzTargetGetKeyspace | str, open_enum_validator(XAmzTargetGetKeyspace)
]
