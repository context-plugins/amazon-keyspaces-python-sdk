from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTypeResponse(SdkBaseModel):
    keyspace_arn: str = Field(alias="keyspaceArn")
    """The unique identifier of the keyspace from which the type was deleted in the format of an Amazon Resource Name
    (ARN)."""

    type_name: str = Field(alias="typeName")
    """The name of the type that was deleted."""


class DeleteTypeResponseDict(TypedDict):
    keyspace_arn: str
    type_name: str
