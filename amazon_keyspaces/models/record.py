from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.origin import OriginOrStr
from .keyspaces_cell_value import KeyspacesCellValue, KeyspacesCellValueDict
from .keyspaces_row import KeyspacesRow, KeyspacesRowDict


class Record(SdkBaseModel):
    event_version: Optional[str] = Field(default=UNSET, alias="eventVersion")
    """The version of the record format, used to track the evolution of the record structure over time."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp indicating when this change data capture record was created."""

    origin: Optional[OriginOrStr] = UNSET
    """The origin or source of this change data capture record."""

    partition_keys: Optional[dict[str, KeyspacesCellValue]] = Field(default=UNSET, alias="partitionKeys")
    """The partition key columns and their values for the affected row."""

    clustering_keys: Optional[dict[str, KeyspacesCellValue]] = Field(default=UNSET, alias="clusteringKeys")
    """The clustering key columns and their values for the affected row, which determine the order of rows within a
    partition."""

    new_image: Optional[KeyspacesRow] = Field(default=UNSET, alias="newImage")
    old_image: Optional[KeyspacesRow] = Field(default=UNSET, alias="oldImage")
    sequence_number: Optional[str] = Field(default=UNSET, alias="sequenceNumber")
    """A unique identifier assigned to this record within the shard, used for ordering and tracking purposes."""


class RecordDict(TypedDict):
    event_version: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    origin: NotRequired[OriginOrStr]
    partition_keys: NotRequired[dict[str, KeyspacesCellValueDict]]
    clustering_keys: NotRequired[dict[str, KeyspacesCellValueDict]]
    new_image: NotRequired[KeyspacesRowDict]
    old_image: NotRequired[KeyspacesRowDict]
    sequence_number: NotRequired[str]
