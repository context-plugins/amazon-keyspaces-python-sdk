from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_specification_summary import CapacitySpecificationSummary, CapacitySpecificationSummaryDict
from .cdc_specification_summary import CdcSpecificationSummary, CdcSpecificationSummaryDict
from .client_side_timestamps import ClientSideTimestamps, ClientSideTimestampsDict
from .comment import Comment, CommentDict
from .encryption_specification import EncryptionSpecification, EncryptionSpecificationDict
from .point_in_time_recovery_summary import PointInTimeRecoverySummary, PointInTimeRecoverySummaryDict
from .replica_specification_summary import ReplicaSpecificationSummary, ReplicaSpecificationSummaryDict
from .schema_definition import SchemaDefinition, SchemaDefinitionDict
from .time_to_live import TimeToLive, TimeToLiveDict
from .warm_throughput_specification_summary import (
    WarmThroughputSpecificationSummary,
    WarmThroughputSpecificationSummaryDict,
)


class GetTableResponse(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that the specified table is stored in."""

    table_name: str = Field(alias="tableName")
    """The name of the specified table."""

    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the specified table."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The creation timestamp of the specified table."""

    status: Optional[str] = UNSET
    """The current status of the specified table."""

    schema_definition: Optional[SchemaDefinition] = Field(default=UNSET, alias="schemaDefinition")
    capacity_specification: Optional[CapacitySpecificationSummary] = Field(default=UNSET, alias="capacitySpecification")
    encryption_specification: Optional[EncryptionSpecification] = Field(default=UNSET, alias="encryptionSpecification")
    point_in_time_recovery: Optional[PointInTimeRecoverySummary] = Field(default=UNSET, alias="pointInTimeRecovery")
    ttl: Optional[TimeToLive] = UNSET
    default_time_to_live: Optional[int] = Field(default=UNSET, alias="defaultTimeToLive")
    """The default Time to Live settings in seconds of the specified table."""

    comment: Optional[Comment] = UNSET
    client_side_timestamps: Optional[ClientSideTimestamps] = Field(default=UNSET, alias="clientSideTimestamps")
    replica_specifications: Optional[list[ReplicaSpecificationSummary]] = Field(
        default=UNSET, alias="replicaSpecifications"
    )
    """Returns the Amazon Web Services Region specific settings of all Regions a multi-Region table is replicated in."""

    latest_stream_arn: Optional[str] = Field(default=UNSET, alias="latestStreamArn")
    """The Amazon Resource Name (ARN) of the stream."""

    cdc_specification: Optional[CdcSpecificationSummary] = Field(default=UNSET, alias="cdcSpecification")
    warm_throughput_specification: Optional[WarmThroughputSpecificationSummary] = Field(
        default=UNSET, alias="warmThroughputSpecification"
    )


class GetTableResponseDict(TypedDict):
    keyspace_name: str
    table_name: str
    resource_arn: str
    creation_timestamp: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    schema_definition: NotRequired[SchemaDefinitionDict]
    capacity_specification: NotRequired[CapacitySpecificationSummaryDict]
    encryption_specification: NotRequired[EncryptionSpecificationDict]
    point_in_time_recovery: NotRequired[PointInTimeRecoverySummaryDict]
    ttl: NotRequired[TimeToLiveDict]
    default_time_to_live: NotRequired[int]
    comment: NotRequired[CommentDict]
    client_side_timestamps: NotRequired[ClientSideTimestampsDict]
    replica_specifications: NotRequired[list[ReplicaSpecificationSummaryDict]]
    latest_stream_arn: NotRequired[str]
    cdc_specification: NotRequired[CdcSpecificationSummaryDict]
    warm_throughput_specification: NotRequired[WarmThroughputSpecificationSummaryDict]
