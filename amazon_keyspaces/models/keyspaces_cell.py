from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .keyspaces_cell_value import KeyspacesCellValue, KeyspacesCellValueDict
from .keyspaces_metadata import KeyspacesMetadata, KeyspacesMetadataDict


class KeyspacesCell(SdkBaseModel):
    value: Optional[KeyspacesCellValue] = UNSET
    """Exactly one member is set."""

    metadata: Optional[KeyspacesMetadata] = UNSET


class KeyspacesCellDict(TypedDict):
    value: NotRequired[KeyspacesCellValueDict]
    metadata: NotRequired[KeyspacesMetadataDict]
