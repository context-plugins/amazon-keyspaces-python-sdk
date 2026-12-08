from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_specification import AutoScalingSpecification, AutoScalingSpecificationDict
from .replica_auto_scaling_specification import ReplicaAutoScalingSpecification, ReplicaAutoScalingSpecificationDict


class GetTableAutoScalingSettingsResponse(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""

    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the table."""

    auto_scaling_specification: Optional[AutoScalingSpecification] = Field(
        default=UNSET, alias="autoScalingSpecification"
    )
    replica_specifications: Optional[list[ReplicaAutoScalingSpecification]] = Field(
        default=UNSET, alias="replicaSpecifications"
    )
    """The Amazon Web Services Region specific settings of a multi-Region table. Returns the settings for all Regions
    the table is replicated in."""


class GetTableAutoScalingSettingsResponseDict(TypedDict):
    keyspace_name: str
    table_name: str
    resource_arn: str
    auto_scaling_specification: NotRequired[AutoScalingSpecificationDict]
    replica_specifications: NotRequired[list[ReplicaAutoScalingSpecificationDict]]
