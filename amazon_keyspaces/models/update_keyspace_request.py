from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_side_timestamps import ClientSideTimestamps, ClientSideTimestampsDict
from .replication_specification import ReplicationSpecification, ReplicationSpecificationDict


class UpdateKeyspaceRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    replication_specification: ReplicationSpecification = Field(alias="replicationSpecification")
    client_side_timestamps: Optional[ClientSideTimestamps] = Field(default=UNSET, alias="clientSideTimestamps")


class UpdateKeyspaceRequestDict(TypedDict):
    keyspace_name: str
    replication_specification: ReplicationSpecificationDict
    client_side_timestamps: NotRequired[ClientSideTimestampsDict]
