from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class CassandraStreamsValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The input fails to satisfy the constraints specified by the service. Check the error details and modify your
    request."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """An error occurred validating your request. See the error message for details."""


class CassandraStreamsValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
