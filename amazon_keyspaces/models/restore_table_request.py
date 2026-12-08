from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_scaling_specification import AutoScalingSpecification, AutoScalingSpecificationDict
from .capacity_specification import CapacitySpecification, CapacitySpecificationDict
from .encryption_specification import EncryptionSpecification, EncryptionSpecificationDict
from .point_in_time_recovery import PointInTimeRecovery, PointInTimeRecoveryDict
from .replica_specification import ReplicaSpecification, ReplicaSpecificationDict
from .tag_model import TagModel, TagModelDict


class RestoreTableRequest(SdkBaseModel):
    source_keyspace_name: str = Field(alias="sourceKeyspaceName")
    """The keyspace name of the source table."""

    source_table_name: str = Field(alias="sourceTableName")
    """The name of the source table."""

    target_keyspace_name: str = Field(alias="targetKeyspaceName")
    """The name of the target keyspace."""

    target_table_name: str = Field(alias="targetTableName")
    """The name of the target table."""

    restore_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="restoreTimestamp")
    """The restore timestamp in ISO 8601 format."""

    capacity_specification_override: Optional[CapacitySpecification] = Field(
        default=UNSET, alias="capacitySpecificationOverride"
    )
    encryption_specification_override: Optional[EncryptionSpecification] = Field(
        default=UNSET, alias="encryptionSpecificationOverride"
    )
    point_in_time_recovery_override: Optional[PointInTimeRecovery] = Field(
        default=UNSET, alias="pointInTimeRecoveryOverride"
    )
    tags_override: Optional[list[TagModel]] = Field(default=UNSET, alias="tagsOverride")
    """A list of key-value pair tags to be attached to the restored table. For more information, see Adding tags and
    labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide."""

    auto_scaling_specification: Optional[AutoScalingSpecification] = Field(
        default=UNSET, alias="autoScalingSpecification"
    )
    replica_specifications: Optional[list[ReplicaSpecification]] = Field(default=UNSET, alias="replicaSpecifications")
    """The optional Region specific settings of a multi-Regional table."""


class RestoreTableRequestDict(TypedDict):
    source_keyspace_name: str
    source_table_name: str
    target_keyspace_name: str
    target_table_name: str
    restore_timestamp: NotRequired[RFC3339DateTime]
    capacity_specification_override: NotRequired[CapacitySpecificationDict]
    encryption_specification_override: NotRequired[EncryptionSpecificationDict]
    point_in_time_recovery_override: NotRequired[PointInTimeRecoveryDict]
    tags_override: NotRequired[list[TagModelDict]]
    auto_scaling_specification: NotRequired[AutoScalingSpecificationDict]
    replica_specifications: NotRequired[list[ReplicaSpecificationDict]]
