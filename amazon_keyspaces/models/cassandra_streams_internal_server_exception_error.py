from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CassandraStreamsInternalServerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The service encountered an internal error. Try your request again."""


class CassandraStreamsInternalServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
