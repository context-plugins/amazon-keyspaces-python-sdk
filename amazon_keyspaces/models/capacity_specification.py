from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacitySpecification(SdkBaseModel):
    throughput_mode: str = Field(alias="throughputMode")
    """The read/write throughput capacity mode for a table. The options are: throughputMode:PAY_PER_REQUEST and
    throughputMode:PROVISIONED - Provisioned capacity mode requires readCapacityUnits and writeCapacityUnits as input.
    The default is throughput_mode:PAY_PER_REQUEST. For more information, see Read/write capacity modes in the Amazon
    Keyspaces Developer Guide."""

    read_capacity_units: Optional[int] = Field(default=UNSET, alias="readCapacityUnits")
    """The throughput capacity specified for read operations defined in read capacity units (RCUs)."""

    write_capacity_units: Optional[int] = Field(default=UNSET, alias="writeCapacityUnits")
    """The throughput capacity specified for write operations defined in write capacity units (WCUs)."""


class CapacitySpecificationDict(TypedDict):
    throughput_mode: str
    read_capacity_units: NotRequired[int]
    write_capacity_units: NotRequired[int]
