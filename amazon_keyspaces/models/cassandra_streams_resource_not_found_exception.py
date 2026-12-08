from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CassandraStreamsResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The requested resource wasn't found. Verify that the resource exists and try again."""


class CassandraStreamsResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
