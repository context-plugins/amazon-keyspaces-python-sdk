from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """You don't have the required permissions to perform this operation. Verify your IAM permissions and try again."""


class AccessDeniedExceptionDict(TypedDict):
    message: NotRequired[str]
