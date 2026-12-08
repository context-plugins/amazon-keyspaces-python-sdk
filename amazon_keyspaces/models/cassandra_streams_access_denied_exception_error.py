from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CassandraStreamsAccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """You don't have sufficient permissions to perform this action."""


class CassandraStreamsAccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
