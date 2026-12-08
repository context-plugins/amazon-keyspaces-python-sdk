from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateKeyspaceResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN)."""


class CreateKeyspaceResponseDict(TypedDict):
    resource_arn: str
