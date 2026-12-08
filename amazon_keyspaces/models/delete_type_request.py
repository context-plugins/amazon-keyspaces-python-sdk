from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTypeRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace of the to be deleted type."""

    type_name: str = Field(alias="typeName")
    """The name of the type to be deleted."""


class DeleteTypeRequestDict(TypedDict):
    keyspace_name: str
    type_name: str
