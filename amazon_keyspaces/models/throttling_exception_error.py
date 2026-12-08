from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The request was denied due to request throttling. Reduce the frequency of requests and try again."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
