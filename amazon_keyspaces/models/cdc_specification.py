from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CdcSpecification(SdkBaseModel):
    status: str
    """The status of the CDC stream. You can enable or disable a stream for a table."""

    view_type: Optional[str] = Field(default=UNSET, alias="viewType")
    """The view type specifies the changes Amazon Keyspaces records for each changed row in the stream. After you create
    the stream, you can't make changes to this selection. The options are: NEW_AND_OLD_IMAGES - both versions of the
    row, before and after the change. This is the default. NEW_IMAGE - the version of the row after the change.
    OLD_IMAGE - the version of the row before the change. KEYS_ONLY - the partition and clustering keys of the row that
    was changed."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags (key-value pairs) that you want to apply to the stream."""

    propagate_tags: Optional[str] = Field(default=UNSET, alias="propagateTags")
    """Specifies that the stream inherits the tags from the table."""


class CdcSpecificationDict(TypedDict):
    status: str
    view_type: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    propagate_tags: NotRequired[str]
