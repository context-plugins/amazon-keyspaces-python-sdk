from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings import AutoScalingSettings, AutoScalingSettingsDict


class ReplicaSpecification(SdkBaseModel):
    region: str
    """The Amazon Web Services Region."""

    read_capacity_units: Optional[int] = Field(default=UNSET, alias="readCapacityUnits")
    """The provisioned read capacity units for the multi-Region table in the specified Amazon Web Services Region."""

    read_capacity_auto_scaling: Optional[AutoScalingSettings] = Field(default=UNSET, alias="readCapacityAutoScaling")


class ReplicaSpecificationDict(TypedDict):
    region: str
    read_capacity_units: NotRequired[int]
    read_capacity_auto_scaling: NotRequired[AutoScalingSettingsDict]
