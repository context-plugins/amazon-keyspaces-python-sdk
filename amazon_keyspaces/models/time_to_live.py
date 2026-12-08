from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeToLive(SdkBaseModel):
    status: str
    """Shows how to enable custom Time to Live (TTL) settings for the specified table."""


class TimeToLiveDict(TypedDict):
    status: str
