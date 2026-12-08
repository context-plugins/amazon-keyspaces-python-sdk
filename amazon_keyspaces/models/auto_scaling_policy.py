from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_tracking_scaling_policy_configuration import (
    TargetTrackingScalingPolicyConfiguration,
    TargetTrackingScalingPolicyConfigurationDict,
)


class AutoScalingPolicy(SdkBaseModel):
    target_tracking_scaling_policy_configuration: Optional[TargetTrackingScalingPolicyConfiguration] = Field(
        default=UNSET, alias="targetTrackingScalingPolicyConfiguration"
    )


class AutoScalingPolicyDict(TypedDict):
    target_tracking_scaling_policy_configuration: NotRequired[TargetTrackingScalingPolicyConfigurationDict]
