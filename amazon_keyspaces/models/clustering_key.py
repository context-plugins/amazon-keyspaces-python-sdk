from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusteringKey(SdkBaseModel):
    name: str
    """The name(s) of the clustering column(s)."""

    order_by: str = Field(alias="orderBy")
    """Sets the ascendant (ASC) or descendant (DESC) order modifier."""


class ClusteringKeyDict(TypedDict):
    name: str
    order_by: str
