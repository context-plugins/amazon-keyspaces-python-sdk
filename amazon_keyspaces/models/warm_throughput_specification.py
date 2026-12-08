from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WarmThroughputSpecification(SdkBaseModel):
    read_units_per_second: Optional[int] = Field(default=UNSET, alias="readUnitsPerSecond")
    """The number of read capacity units per second to pre-warm the table for read capacity throughput. The minimum
    value is 1."""

    write_units_per_second: Optional[int] = Field(default=UNSET, alias="writeUnitsPerSecond")
    """The number of write capacity units per second to pre-warm the table for write capacity throughput. The minimum
    value is 1."""


class WarmThroughputSpecificationDict(TypedDict):
    read_units_per_second: NotRequired[int]
    write_units_per_second: NotRequired[int]
