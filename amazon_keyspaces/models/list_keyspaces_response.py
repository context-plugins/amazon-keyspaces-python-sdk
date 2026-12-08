from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .keyspace_summary import KeyspaceSummary, KeyspaceSummaryDict


class ListKeyspacesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. This is the NextToken from a previously truncated response."""

    keyspaces: list[KeyspaceSummary]
    """A list of keyspaces."""


class ListKeyspacesResponseDict(TypedDict):
    next_token: NotRequired[str]
    keyspaces: list[KeyspaceSummaryDict]
