from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CdcSpecificationSummary(SdkBaseModel):
    status: str
    """The status of the CDC stream. Specifies if the table has a CDC stream."""

    view_type: Optional[str] = Field(default=UNSET, alias="viewType")
    """The view type specifies the changes Amazon Keyspaces records for each changed row in the stream. This setting
    can't be changed, after the stream has been created. The options are: NEW_AND_OLD_IMAGES - both versions of the row,
    before and after the change. This is the default. NEW_IMAGE - the version of the row after the change. OLD_IMAGE -
    the version of the row before the change. KEYS_ONLY - the partition and clustering keys of the row that was
    changed."""


class CdcSpecificationSummaryDict(TypedDict):
    status: str
    view_type: NotRequired[str]
