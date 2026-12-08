from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteKeyspaceRequest(SdkBaseModel):
    keyspace_name: str = Field(alias="keyspaceName")
    """The name of the keyspace to be deleted."""


class DeleteKeyspaceRequestDict(TypedDict):
    keyspace_name: str
