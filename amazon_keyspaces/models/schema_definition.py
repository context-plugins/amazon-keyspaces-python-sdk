from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .clustering_key import ClusteringKey, ClusteringKeyDict
from .column_definition import ColumnDefinition, ColumnDefinitionDict
from .partition_key import PartitionKey, PartitionKeyDict
from .static_column import StaticColumn, StaticColumnDict


class SchemaDefinition(SdkBaseModel):
    all_columns: list[ColumnDefinition] = Field(alias="allColumns")
    """The regular columns of the table."""

    partition_keys: list[PartitionKey] = Field(alias="partitionKeys")
    """The columns that are part of the partition key of the table ."""

    clustering_keys: Optional[list[ClusteringKey]] = Field(default=UNSET, alias="clusteringKeys")
    """The columns that are part of the clustering key of the table."""

    static_columns: Optional[list[StaticColumn]] = Field(default=UNSET, alias="staticColumns")
    """The columns that have been defined as STATIC. Static columns store values that are shared by all rows in the same
    partition."""


class SchemaDefinitionDict(TypedDict):
    all_columns: list[ColumnDefinitionDict]
    partition_keys: list[PartitionKeyDict]
    clustering_keys: NotRequired[list[ClusteringKeyDict]]
    static_columns: NotRequired[list[StaticColumnDict]]
