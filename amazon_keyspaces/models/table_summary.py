from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TableSummary(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace that the table is stored in."""

    table_name: str = Field(alias="tableName")
    """The name of the table."""

    resource_arn: str = Field(alias="resourceArn")
    """The unique identifier of the table in the format of an Amazon Resource Name (ARN)."""


class TableSummaryDict(TypedDict):
    keyspace_name: str
    table_name: str
    resource_arn: str
