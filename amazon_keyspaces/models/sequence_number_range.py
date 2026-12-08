from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequenceNumberRange(SdkBaseModel):
    starting_sequence_number: Optional[str] = Field(default=UNSET, alias="startingSequenceNumber")
    """The starting sequence number of the range."""

    ending_sequence_number: Optional[str] = Field(default=UNSET, alias="endingSequenceNumber")
    """The ending sequence number of the range, which may be null for open-ended ranges."""


class SequenceNumberRangeDict(TypedDict):
    starting_sequence_number: NotRequired[str]
    ending_sequence_number: NotRequired[str]
