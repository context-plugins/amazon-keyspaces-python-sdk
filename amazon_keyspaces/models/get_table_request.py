from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTableRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that the table is stored in."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""


class GetTableRequestDict(TypedDict):
    keyspace_name: str
    table_name: str
