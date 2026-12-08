from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. This is the NextToken from a previously truncated response."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags."""


class ListTagsForResourceResponseDict(TypedDict):
    next_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
