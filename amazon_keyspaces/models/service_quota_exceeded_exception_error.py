from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The requested operation would exceed the service quota for this resource. Review the service quotas and adjust
    your request accordingly."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
