from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_definition import FieldDefinition, FieldDefinitionDict


class CreateTypeRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    type_name: str = Field(alias="typeName")
    """The name of the user-defined type. UDT names must contain 48 characters or less, must begin with an alphabetic
    character, and can only contain alpha-numeric characters and underscores. Amazon Keyspaces converts upper case
    characters automatically into lower case characters. Alternatively, you can declare a UDT name in double quotes.
    When declaring a UDT name inside double quotes, Amazon Keyspaces preserves upper casing and allows special
    characters. You can also use double quotes as part of the name when you create the UDT, but you must escape each
    double quote character with an additional dou"""

    field_definitions: list[FieldDefinition] = Field(alias="fieldDefinitions")
    """The field definitions, consisting of names and types, that define this type."""


class CreateTypeRequestDict(TypedDict):
    keyspace_name: str
    type_name: str
    field_definitions: list[FieldDefinitionDict]
