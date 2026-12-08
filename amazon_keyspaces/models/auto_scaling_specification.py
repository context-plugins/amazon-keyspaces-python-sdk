from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings import AutoScalingSettings, AutoScalingSettingsDict


class AutoScalingSpecification(SdkBaseModel):
    write_capacity_auto_scaling: Optional[AutoScalingSettings] = Field(default=UNSET, alias="writeCapacityAutoScaling")
    read_capacity_auto_scaling: Optional[AutoScalingSettings] = Field(default=UNSET, alias="readCapacityAutoScaling")


class AutoScalingSpecificationDict(TypedDict):
    write_capacity_auto_scaling: NotRequired[AutoScalingSettingsDict]
    read_capacity_auto_scaling: NotRequired[AutoScalingSettingsDict]
