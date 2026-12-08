from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTablesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token. To resume pagination, provide the NextToken value as an argument of a subsequent API
    invocation."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The total number of tables to return in the output. If the total number of tables available is more than the
    value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as an
    argument of a subsequent API invocation."""

    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""


class ListTablesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    keyspace_name: str
