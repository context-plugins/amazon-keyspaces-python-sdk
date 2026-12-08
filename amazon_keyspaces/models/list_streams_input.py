from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListStreamsInput(SdkBaseModel):
    keyspace_name: Optional[str] = Field(default=UNSET, alias="keyspaceName")
    """The name of the keyspace for which to list streams. If specified, only streams associated with tables in this
    keyspace are returned. If omitted, streams from all keyspaces are included in the results."""

    table_name: Optional[str] = Field(default=UNSET, alias="tableName")
    """The name of the table for which to list streams. Must be used together with keyspaceName. If specified, only
    streams associated with this specific table are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of streams to return in a single ListStreams request. The default value is 100. The minimum
    value is 1 and the maximum value is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An optional pagination token provided by a previous ListStreams operation. If this parameter is specified, the
    response includes only records beyond the token, up to the value specified by maxResults."""


class ListStreamsInputDict(TypedDict):
    keyspace_name: NotRequired[str]
    table_name: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
