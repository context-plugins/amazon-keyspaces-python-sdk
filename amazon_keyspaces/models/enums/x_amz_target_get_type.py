from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetType(str, Enum):
    KEYSPACES_SERVICE_GET_TYPE = "KeyspacesService.GetType"

    __str__ = str.__str__


XAmzTargetGetTypeOrStr: TypeAlias = Annotated[XAmzTargetGetType | str, open_enum_validator(XAmzTargetGetType)]
