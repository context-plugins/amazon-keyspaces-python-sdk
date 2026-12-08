from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .keyspaces_cell import KeyspacesCell, KeyspacesCellDict
from .keyspaces_metadata import KeyspacesMetadata, KeyspacesMetadataDict


class KeyspacesRow(SdkBaseModel):
    value_cells: Optional[dict[str, KeyspacesCell]] = Field(default=UNSET, alias="valueCells")
    """A map of regular (non-static) column cells in the row, where keys are column names and values are the
    corresponding cells."""

    static_cells: Optional[dict[str, KeyspacesCell]] = Field(default=UNSET, alias="staticCells")
    """A map of static column cells shared by all rows with the same partition key, where keys are column names and
    values are the corresponding cells."""

    row_metadata: Optional[KeyspacesMetadata] = Field(default=UNSET, alias="rowMetadata")


class KeyspacesRowDict(TypedDict):
    value_cells: NotRequired[dict[str, KeyspacesCellDict]]
    static_cells: NotRequired[dict[str, KeyspacesCellDict]]
    row_metadata: NotRequired[KeyspacesMetadataDict]
