from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_specification import AutoScalingSpecification, AutoScalingSpecificationDict
from .capacity_specification import CapacitySpecification, CapacitySpecificationDict
from .cdc_specification import CdcSpecification, CdcSpecificationDict
from .client_side_timestamps import ClientSideTimestamps, ClientSideTimestampsDict
from .comment import Comment, CommentDict
from .encryption_specification import EncryptionSpecification, EncryptionSpecificationDict
from .point_in_time_recovery import PointInTimeRecovery, PointInTimeRecoveryDict
from .replica_specification import ReplicaSpecification, ReplicaSpecificationDict
from .schema_definition import SchemaDefinition, SchemaDefinitionDict
from .tag_model import TagModel, TagModelDict
from .time_to_live import TimeToLive, TimeToLiveDict
from .warm_throughput_specification import WarmThroughputSpecification, WarmThroughputSpecificationDict


class CreateTableRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that the table is going to be created in."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""

    schema_definition: SchemaDefinition = Field(alias="schemaDefinition")
    comment: Optional[Comment] = UNSET
    capacity_specification: Optional[CapacitySpecification] = Field(default=UNSET, alias="capacitySpecification")
    encryption_specification: Optional[EncryptionSpecification] = Field(default=UNSET, alias="encryptionSpecification")
    point_in_time_recovery: Optional[PointInTimeRecovery] = Field(default=UNSET, alias="pointInTimeRecovery")
    ttl: Optional[TimeToLive] = UNSET
    default_time_to_live: Optional[int] = Field(default=UNSET, alias="defaultTimeToLive")
    """The default Time to Live setting in seconds for the table. For more information, see Setting the default TTL
    value for a table in the Amazon Keyspaces Developer Guide."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of key-value pair tags to be attached to the resource. For more information, see Adding tags and labels to
    Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide."""

    client_side_timestamps: Optional[ClientSideTimestamps] = Field(default=UNSET, alias="clientSideTimestamps")
    auto_scaling_specification: Optional[AutoScalingSpecification] = Field(
        default=UNSET, alias="autoScalingSpecification"
    )
    replica_specifications: Optional[list[ReplicaSpecification]] = Field(default=UNSET, alias="replicaSpecifications")
    """The optional Amazon Web Services Region specific settings of a multi-Region table. These settings overwrite the
    general settings of the table for the specified Region. For a multi-Region table in provisioned capacity mode, you
    can configure the table's read capacity differently for each Region's replica. The write capacity, however, remains
    synchronized between all replicas to ensure that there's enough capacity to replicate writes across all Regions. To
    define the read capacity for a table replica in a specific Region, you can do so by configuring the following
    parameters. region: The Region"""

    cdc_specification: Optional[CdcSpecification] = Field(default=UNSET, alias="cdcSpecification")
    warm_throughput_specification: Optional[WarmThroughputSpecification] = Field(
        default=UNSET, alias="warmThroughputSpecification"
    )


class CreateTableRequestDict(TypedDict):
    keyspace_name: str
    table_name: str
    schema_definition: SchemaDefinitionDict
    comment: NotRequired[CommentDict]
    capacity_specification: NotRequired[CapacitySpecificationDict]
    encryption_specification: NotRequired[EncryptionSpecificationDict]
    point_in_time_recovery: NotRequired[PointInTimeRecoveryDict]
    ttl: NotRequired[TimeToLiveDict]
    default_time_to_live: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    client_side_timestamps: NotRequired[ClientSideTimestampsDict]
    auto_scaling_specification: NotRequired[AutoScalingSpecificationDict]
    replica_specifications: NotRequired[list[ReplicaSpecificationDict]]
    cdc_specification: NotRequired[CdcSpecificationDict]
    warm_throughput_specification: NotRequired[WarmThroughputSpecificationDict]
