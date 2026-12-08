from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyspacesMetadata(SdkBaseModel):
    expiration_time: Optional[str] = Field(default=UNSET, alias="expirationTime")
    """The time at which the associated data will expire, based on the time-to-live (TTL) setting."""

    write_time: Optional[str] = Field(default=UNSET, alias="writeTime")
    """The timestamp at which the associated data was written to the database."""


class KeyspacesMetadataDict(TypedDict):
    expiration_time: NotRequired[str]
    write_time: NotRequired[str]
