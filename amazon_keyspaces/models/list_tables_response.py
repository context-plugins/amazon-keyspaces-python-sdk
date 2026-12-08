from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_summary import TableSummary, TableSummaryDict


class ListTablesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. This is the NextToken from a previously truncated response."""

    tables: Optional[list[TableSummary]] = UNSET
    """A list of tables."""


class ListTablesResponseDict(TypedDict):
    next_token: NotRequired[str]
    tables: NotRequired[list[TableSummaryDict]]
