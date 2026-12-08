from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListKeyspaces(str, Enum):
    KEYSPACES_SERVICE_LIST_KEYSPACES = "KeyspacesService.ListKeyspaces"

    __str__ = str.__str__


XAmzTargetListKeyspacesOrStr: TypeAlias = Annotated[
    XAmzTargetListKeyspaces | str, open_enum_validator(XAmzTargetListKeyspaces)
]
