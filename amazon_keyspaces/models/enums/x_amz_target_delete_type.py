from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteType(str, Enum):
    KEYSPACES_SERVICE_DELETE_TYPE = "KeyspacesService.DeleteType"

    __str__ = str.__str__


XAmzTargetDeleteTypeOrStr: TypeAlias = Annotated[XAmzTargetDeleteType | str, open_enum_validator(XAmzTargetDeleteType)]
