from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerException(SdkBaseModel):
    message: Optional[str] = UNSET
    """An internal service error occurred. Retry your request. If the problem persists, contact Amazon Web Services
    Support."""


class InternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
