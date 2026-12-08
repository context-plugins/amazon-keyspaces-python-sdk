from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetTrackingScalingPolicyConfiguration(SdkBaseModel):
    disable_scale_in: Optional[bool] = Field(default=UNSET, alias="disableScaleIn")
    """Specifies if scale-in is enabled. When auto scaling automatically decreases capacity for a table, the table
    scales in. When scaling policies are set, they can't scale in the table lower than its minimum capacity."""

    scale_in_cooldown: Optional[int] = Field(default=UNSET, alias="scaleInCooldown")
    """Specifies a scale-in cool down period. A cooldown period in seconds between scaling activities that lets the
    table stabilize before another scaling activity starts."""

    scale_out_cooldown: Optional[int] = Field(default=UNSET, alias="scaleOutCooldown")
    """Specifies a scale out cool down period. A cooldown period in seconds between scaling activities that lets the
    table stabilize before another scaling activity starts."""

    target_value: float = Field(alias="targetValue")
    """Specifies the target value for the target tracking auto scaling policy. Amazon Keyspaces auto scaling scales up
    capacity automatically when traffic exceeds this target utilization rate, and then back down when it falls below the
    target. This ensures that the ratio of consumed capacity to provisioned capacity stays at or near this value. You
    define targetValue as a percentage. A double between 20 and 90."""


class TargetTrackingScalingPolicyConfigurationDict(TypedDict):
    disable_scale_in: NotRequired[bool]
    scale_in_cooldown: NotRequired[int]
    scale_out_cooldown: NotRequired[int]
    target_value: float
