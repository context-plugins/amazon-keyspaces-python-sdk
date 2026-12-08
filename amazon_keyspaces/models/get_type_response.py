from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .field_definition import FieldDefinition, FieldDefinitionDict


class GetTypeResponse(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that contains this type."""

    type_name: str = Field(alias="typeName")
    """The name of the type."""

    field_definitions: Optional[list[FieldDefinition]] = Field(default=UNSET, alias="fieldDefinitions")
    """The names and types that define this type."""

    last_modified_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTimestamp")
    """The timestamp that shows when this type was last modified."""

    status: Optional[str] = UNSET
    """The status of this type."""

    direct_referring_tables: Optional[list[str]] = Field(default=UNSET, alias="directReferringTables")
    """The tables that use this type."""

    direct_parent_types: Optional[list[str]] = Field(default=UNSET, alias="directParentTypes")
    """The types that use this type."""

    max_nesting_depth: Optional[int] = Field(default=UNSET, alias="maxNestingDepth")
    """The level of nesting implemented for this type."""

    keyspace_arn: str = Field(alias="keyspaceArn")
    """The unique identifier of the keyspace that contains this type in the format of an Amazon Resource Name (ARN)."""


class GetTypeResponseDict(TypedDict):
    keyspace_name: str
    type_name: str
    field_definitions: NotRequired[list[FieldDefinitionDict]]
    last_modified_timestamp: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    direct_referring_tables: NotRequired[list[str]]
    direct_parent_types: NotRequired[list[str]]
    max_nesting_depth: NotRequired[int]
    keyspace_arn: str
