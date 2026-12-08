from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonKeyspacesOperationsApi(str, Enum):
    KEYSPACES_SERVICE_GET_TABLE_AUTO_SCALING_SETTINGS = "KeyspacesService.GetTableAutoScalingSettings"

    __str__ = str.__str__


XAmzTargetAmazonKeyspacesOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonKeyspacesOperationsApi | str, open_enum_validator(XAmzTargetAmazonKeyspacesOperationsApi)
]
