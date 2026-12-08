from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy import AutoScalingPolicy, AutoScalingPolicyDict


class AutoScalingSettings(SdkBaseModel):
    auto_scaling_disabled: Optional[bool] = Field(default=UNSET, alias="autoScalingDisabled")
    """This optional parameter enables auto scaling for the table if set to false."""

    minimum_units: Optional[int] = Field(default=UNSET, alias="minimumUnits")
    """The minimum level of throughput the table should always be ready to support. The value must be between 1 and the
    max throughput per second quota for your account (40,000 by default)."""

    maximum_units: Optional[int] = Field(default=UNSET, alias="maximumUnits")
    """Manage costs by specifying the maximum amount of throughput to provision. The value must be between 1 and the max
    throughput per second quota for your account (40,000 by default)."""

    scaling_policy: Optional[AutoScalingPolicy] = Field(default=UNSET, alias="scalingPolicy")


class AutoScalingSettingsDict(TypedDict):
    auto_scaling_disabled: NotRequired[bool]
    minimum_units: NotRequired[int]
    maximum_units: NotRequired[int]
    scaling_policy: NotRequired[AutoScalingPolicyDict]
