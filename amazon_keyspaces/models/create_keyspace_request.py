from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_specification import ReplicationSpecification, ReplicationSpecificationDict
from .tag_model import TagModel, TagModelDict


class CreateKeyspaceRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace to be created."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of key-value pair tags to be attached to the keyspace. For more information, see Adding tags and labels to
    Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide."""

    replication_specification: Optional[ReplicationSpecification] = Field(
        default=UNSET, alias="replicationSpecification"
    )


class CreateKeyspaceRequestDict(TypedDict):
    keyspace_name: str
    tags: NotRequired[list[TagModelDict]]
    replication_specification: NotRequired[ReplicationSpecificationDict]
