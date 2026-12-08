from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """An error occurred validating your request. See the error message for details."""

    INVALID_FORMAT = "InvalidFormat"
    TRIMMED_DATA_ACCESS = "TrimmedDataAccess"
    EXPIRED_ITERATOR = "ExpiredIterator"
    EXPIRED_NEXT_TOKEN = "ExpiredNextToken"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
