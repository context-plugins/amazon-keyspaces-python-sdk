from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldDefinition(SdkBaseModel):
    name: str
    """The identifier."""

    type_: str = Field(alias="type")
    """Any supported Cassandra data type, including collections and other user-defined types that are contained in the
    same keyspace. For more information, see Cassandra data type support in the Amazon Keyspaces Developer Guide."""


class FieldDefinitionDict(TypedDict):
    name: str
    type_: str
