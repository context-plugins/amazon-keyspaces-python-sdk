from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonKeyspacesTablesApi(str, Enum):
    KEYSPACES_SERVICE_CREATE_TABLE = "KeyspacesService.CreateTable"

    __str__ = str.__str__


XAmzTargetAmazonKeyspacesTablesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonKeyspacesTablesApi | str, open_enum_validator(XAmzTargetAmazonKeyspacesTablesApi)
]
