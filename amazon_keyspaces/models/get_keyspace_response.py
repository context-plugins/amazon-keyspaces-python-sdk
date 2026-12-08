from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group_status import ReplicationGroupStatus, ReplicationGroupStatusDict


class GetKeyspaceResponse(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    resource_arn: str = Field(alias="resourceArn")
    """Returns the ARN of the keyspace."""

    replication_strategy: str = Field(alias="replicationStrategy")
    """Returns the replication strategy of the keyspace. The options are SINGLE_REGION or MULTI_REGION."""

    replication_regions: Optional[list[str]] = Field(default=UNSET, alias="replicationRegions")
    """If the replicationStrategy of the keyspace is MULTI_REGION, a list of replication Regions is returned."""

    replication_group_statuses: Optional[list[ReplicationGroupStatus]] = Field(
        default=UNSET, alias="replicationGroupStatuses"
    )
    """A list of all Regions the keyspace is replicated in after the update keyspace operation and their status."""


class GetKeyspaceResponseDict(TypedDict):
    keyspace_name: str
    resource_arn: str
    replication_strategy: str
    replication_regions: NotRequired[list[str]]
    replication_group_statuses: NotRequired[list[ReplicationGroupStatusDict]]
