from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_specification_summary import CapacitySpecificationSummary, CapacitySpecificationSummaryDict
from .warm_throughput_specification_summary import (
    WarmThroughputSpecificationSummary,
    WarmThroughputSpecificationSummaryDict,
)


class ReplicaSpecificationSummary(SdkBaseModel):
    region: Optional[str] = UNSET
    """The Amazon Web Services Region."""

    status: Optional[str] = UNSET
    """The status of the multi-Region table in the specified Amazon Web Services Region."""

    capacity_specification: Optional[CapacitySpecificationSummary] = Field(default=UNSET, alias="capacitySpecification")
    warm_throughput_specification: Optional[WarmThroughputSpecificationSummary] = Field(
        default=UNSET, alias="warmThroughputSpecification"
    )


class ReplicaSpecificationSummaryDict(TypedDict):
    region: NotRequired[str]
    status: NotRequired[str]
    capacity_specification: NotRequired[CapacitySpecificationSummaryDict]
    warm_throughput_specification: NotRequired[WarmThroughputSpecificationSummaryDict]
