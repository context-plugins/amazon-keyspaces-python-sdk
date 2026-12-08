from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTableAutoScalingSettingsRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""


class GetTableAutoScalingSettingsRequestDict(TypedDict):
    keyspace_name: str
    table_name: str
