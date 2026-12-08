from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_specification import AutoScalingSpecification, AutoScalingSpecificationDict


class ReplicaAutoScalingSpecification(SdkBaseModel):
    region: Optional[str] = UNSET
    """The Amazon Web Services Region."""

    auto_scaling_specification: Optional[AutoScalingSpecification] = Field(
        default=UNSET, alias="autoScalingSpecification"
    )


class ReplicaAutoScalingSpecificationDict(TypedDict):
    region: NotRequired[str]
    auto_scaling_specification: NotRequired[AutoScalingSpecificationDict]
