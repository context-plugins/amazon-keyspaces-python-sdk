from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the Amazon Keyspaces resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API
    invocation."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The total number of tags to return in the output. If the total number of tags available is more than the value
    specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as an argument
    of a subsequent API invocation."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
