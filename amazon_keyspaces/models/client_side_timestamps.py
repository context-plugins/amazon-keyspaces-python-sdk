from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClientSideTimestamps(SdkBaseModel):
    status: str
    """Shows how to enable client-side timestamps settings for the specified table."""


class ClientSideTimestampsDict(TypedDict):
    status: str
