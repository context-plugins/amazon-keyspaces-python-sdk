from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonKeyspacesTypeApi(str, Enum):
    KEYSPACES_SERVICE_CREATE_TYPE = "KeyspacesService.CreateType"

    __str__ = str.__str__


XAmzTargetAmazonKeyspacesTypeApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonKeyspacesTypeApi | str, open_enum_validator(XAmzTargetAmazonKeyspacesTypeApi)
]
