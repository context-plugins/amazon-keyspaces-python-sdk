from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTypes(str, Enum):
    KEYSPACES_SERVICE_LIST_TYPES = "KeyspacesService.ListTypes"

    __str__ = str.__str__


XAmzTargetListTypesOrStr: TypeAlias = Annotated[XAmzTargetListTypes | str, open_enum_validator(XAmzTargetListTypes)]
