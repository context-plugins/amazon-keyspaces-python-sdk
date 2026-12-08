from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ColumnDefinition(SdkBaseModel):
    name: str
    """The name of the column."""

    type_: str = Field(alias="type")
    """The data type of the column. For a list of available data types, see Data types in the Amazon Keyspaces Developer
    Guide."""


class ColumnDefinitionDict(TypedDict):
    name: str
    type_: str
