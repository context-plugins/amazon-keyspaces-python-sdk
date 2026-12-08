from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTableRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace of the to be deleted table."""

    table_name: str = Field(alias="tableName")
    """The name of the table to be deleted."""


class DeleteTableRequestDict(TypedDict):
    keyspace_name: str
    table_name: str
