from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The request parameters are invalid or malformed. Review the API documentation and correct the request format."""


class ValidationExceptionDict(TypedDict):
    message: NotRequired[str]
