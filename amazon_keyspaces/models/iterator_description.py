from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.iterator_position import IteratorPositionOrStr


class IteratorDescription(SdkBaseModel):
    iterator_position: Optional[IteratorPositionOrStr] = Field(default=UNSET, alias="iteratorPosition")
    """Indicates the current iterator's position within the shard. The possible values are: AT_TIP - No more records are
    currently available. BEHIND_TIP - Additional records may be available. Stream progresses in absence of customer
    records. BEHIND_TIP with an empty changeRecords list indicates the stream is progressing but no customer records are
    available at this position. Continue polling normally."""


class IteratorDescriptionDict(TypedDict):
    iterator_position: NotRequired[IteratorPositionOrStr]
