from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTableResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The unique identifier of the table in the format of an Amazon Resource Name (ARN)."""


class CreateTableResponseDict(TypedDict):
    resource_arn: str
