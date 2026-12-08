from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream import Stream, StreamDict


class ListStreamsOutput(SdkBaseModel):
    streams: Optional[list[Stream]] = UNSET
    """An array of stream objects, each containing summary information about a stream including its ARN, status, and
    associated table information. This list includes all streams that match the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in a subsequent ListStreams request. This token is returned if the response
    contains more streams than can be returned in a single response based on the maxResults parameter."""


class ListStreamsOutputDict(TypedDict):
    streams: NotRequired[list[StreamDict]]
    next_token: NotRequired[str]
