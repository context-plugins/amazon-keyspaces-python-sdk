from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CassandraStreamsInternalServerException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The service encountered an internal error. Try your request again."""


class CassandraStreamsInternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
