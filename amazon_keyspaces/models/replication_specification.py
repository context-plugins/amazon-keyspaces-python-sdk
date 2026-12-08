from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationSpecification(SdkBaseModel):
    replication_strategy: str = Field(alias="replicationStrategy")
    """The replicationStrategy of a keyspace, the required value is SINGLE_REGION or MULTI_REGION."""

    region_list: Optional[list[str]] = Field(default=UNSET, alias="regionList")
    """The regionList contains the Amazon Web Services Regions where the keyspace is replicated in."""


class ReplicationSpecificationDict(TypedDict):
    replication_strategy: str
    region_list: NotRequired[list[str]]
