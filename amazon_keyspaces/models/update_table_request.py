from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_specification import AutoScalingSpecification, AutoScalingSpecificationDict
from .capacity_specification import CapacitySpecification, CapacitySpecificationDict
from .cdc_specification import CdcSpecification, CdcSpecificationDict
from .client_side_timestamps import ClientSideTimestamps, ClientSideTimestampsDict
from .column_definition import ColumnDefinition, ColumnDefinitionDict
from .encryption_specification import EncryptionSpecification, EncryptionSpecificationDict
from .point_in_time_recovery import PointInTimeRecovery, PointInTimeRecoveryDict
from .replica_specification import ReplicaSpecification, ReplicaSpecificationDict
from .time_to_live import TimeToLive, TimeToLiveDict
from .warm_throughput_specification import WarmThroughputSpecification, WarmThroughputSpecificationDict


class UpdateTableRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace the specified table is stored in."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""

    add_columns: Optional[list[ColumnDefinition]] = Field(default=UNSET, alias="addColumns")
    """For each column to be added to the specified table: name - The name of the column. type - An Amazon Keyspaces
    data type. For more information, see Data types in the Amazon Keyspaces Developer Guide."""

    capacity_specification: Optional[CapacitySpecification] = Field(default=UNSET, alias="capacitySpecification")
    encryption_specification: Optional[EncryptionSpecification] = Field(default=UNSET, alias="encryptionSpecification")
    point_in_time_recovery: Optional[PointInTimeRecovery] = Field(default=UNSET, alias="pointInTimeRecovery")
    ttl: Optional[TimeToLive] = UNSET
    default_time_to_live: Optional[int] = Field(default=UNSET, alias="defaultTimeToLive")
    """The default Time to Live setting in seconds for the table. For more information, see Setting the default TTL
    value for a table in the Amazon Keyspaces Developer Guide."""

    client_side_timestamps: Optional[ClientSideTimestamps] = Field(default=UNSET, alias="clientSideTimestamps")
    auto_scaling_specification: Optional[AutoScalingSpecification] = Field(
        default=UNSET, alias="autoScalingSpecification"
    )
    replica_specifications: Optional[list[ReplicaSpecification]] = Field(default=UNSET, alias="replicaSpecifications")
    """The Region specific settings of a multi-Regional table."""

    cdc_specification: Optional[CdcSpecification] = Field(default=UNSET, alias="cdcSpecification")
    warm_throughput_specification: Optional[WarmThroughputSpecification] = Field(
        default=UNSET, alias="warmThroughputSpecification"
    )


class UpdateTableRequestDict(TypedDict):
    keyspace_name: str
    table_name: str
    add_columns: NotRequired[list[ColumnDefinitionDict]]
    capacity_specification: NotRequired[CapacitySpecificationDict]
    encryption_specification: NotRequired[EncryptionSpecificationDict]
    point_in_time_recovery: NotRequired[PointInTimeRecoveryDict]
    ttl: NotRequired[TimeToLiveDict]
    default_time_to_live: NotRequired[int]
    client_side_timestamps: NotRequired[ClientSideTimestampsDict]
    auto_scaling_specification: NotRequired[AutoScalingSpecificationDict]
    replica_specifications: NotRequired[list[ReplicaSpecificationDict]]
    cdc_specification: NotRequired[CdcSpecificationDict]
    warm_throughput_specification: NotRequired[WarmThroughputSpecificationDict]
