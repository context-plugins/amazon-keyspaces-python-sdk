from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PartitionKey(SdkBaseModel):
    name: str
    """The name(s) of the partition key column(s)."""


class PartitionKeyDict(TypedDict):
    name: str
