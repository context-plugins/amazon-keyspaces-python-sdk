from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTypesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token. To resume pagination, provide the NextToken value as an argument of a subsequent API
    invocation."""

    types: list[str]
    """The list of types contained in the specified keyspace."""


class ListTypesResponseDict(TypedDict):
    next_token: NotRequired[str]
    types: list[str]
