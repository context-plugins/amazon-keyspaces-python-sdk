from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRecords(str, Enum):
    KEYSPACES_STREAMS_GET_RECORDS = "KeyspacesStreams.GetRecords"

    __str__ = str.__str__


XAmzTargetGetRecordsOrStr: TypeAlias = Annotated[XAmzTargetGetRecords | str, open_enum_validator(XAmzTargetGetRecords)]
