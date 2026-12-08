from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WarmThroughputSpecificationSummary(SdkBaseModel):
    read_units_per_second: int = Field(alias="readUnitsPerSecond")
    """The number of read capacity units per second currently configured for warm throughput."""

    write_units_per_second: int = Field(alias="writeUnitsPerSecond")
    """The number of write capacity units per second currently configured for warm throughput."""

    status: str
    """The current status of the warm throughput configuration. Valid values are AVAILABLE when the configuration is
    active, and UPDATING when changes are being applied."""


class WarmThroughputSpecificationSummaryDict(TypedDict):
    read_units_per_second: int
    write_units_per_second: int
    status: str
