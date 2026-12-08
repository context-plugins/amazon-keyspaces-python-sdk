from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationGroupStatus(SdkBaseModel):
    region: str
    """The name of the Region that was added to the keyspace."""

    keyspace_status: str = Field(alias="keyspaceStatus")
    """The status of the keyspace."""

    tables_replication_progress: Optional[str] = Field(default=UNSET, alias="tablesReplicationProgress")
    """This shows the replication progress of tables in the keyspace. The value is expressed as a percentage of the
    newly replicated tables with status Active compared to the total number of tables in the keyspace."""


class ReplicationGroupStatusDict(TypedDict):
    region: str
    keyspace_status: str
    tables_replication_progress: NotRequired[str]
