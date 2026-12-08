from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyspaceSummary(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    resource_arn: str = Field(alias="resourceArn")
    """The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN)."""

    replication_strategy: str = Field(alias="replicationStrategy")
    """This property specifies if a keyspace is a single Region keyspace or a multi-Region keyspace. The available
    values are SINGLE_REGION or MULTI_REGION."""

    replication_regions: Optional[list[str]] = Field(default=UNSET, alias="replicationRegions")
    """If the replicationStrategy of the keyspace is MULTI_REGION, a list of replication Regions is returned."""


class KeyspaceSummaryDict(TypedDict):
    keyspace_name: str
    resource_arn: str
    replication_strategy: str
    replication_regions: NotRequired[list[str]]
