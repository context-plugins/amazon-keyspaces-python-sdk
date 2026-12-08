from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTables(str, Enum):
    KEYSPACES_SERVICE_LIST_TABLES = "KeyspacesService.ListTables"

    __str__ = str.__str__


XAmzTargetListTablesOrStr: TypeAlias = Annotated[XAmzTargetListTables | str, open_enum_validator(XAmzTargetListTables)]
