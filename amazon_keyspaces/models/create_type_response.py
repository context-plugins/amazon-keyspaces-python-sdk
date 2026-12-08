from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTypeResponse(SdkBaseModel):
    keyspace_arn: str = Field(alias="keyspaceArn")
    """The unique identifier of the keyspace that contains the new type in the format of an Amazon Resource Name
    (ARN)."""

    type_name: str = Field(alias="typeName")
    """The formatted name of the user-defined type that was created. Note that Amazon Keyspaces requires the formatted
    name of the type for other operations, for example GetType."""


class CreateTypeResponseDict(TypedDict):
    keyspace_arn: str
    type_name: str
