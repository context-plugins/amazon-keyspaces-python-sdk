from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTypeRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that contains this type."""

    type_name: str = Field(alias="typeName")
    """The formatted name of the type. For example, if the name of the type was created without double quotes, Amazon
    Keyspaces saved the name in lower-case characters. If the name was created in double quotes, you must use double
    quotes to specify the type name."""


class GetTypeRequestDict(TypedDict):
    keyspace_name: str
    type_name: str
