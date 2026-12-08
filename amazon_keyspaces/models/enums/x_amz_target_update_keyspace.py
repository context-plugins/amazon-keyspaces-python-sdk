from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateKeyspace(str, Enum):
    KEYSPACES_SERVICE_UPDATE_KEYSPACE = "KeyspacesService.UpdateKeyspace"

    __str__ = str.__str__


XAmzTargetUpdateKeyspaceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateKeyspace | str, open_enum_validator(XAmzTargetUpdateKeyspace)
]
