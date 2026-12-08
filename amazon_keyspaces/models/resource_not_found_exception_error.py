from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The specified resource was not found. Verify the resource identifier and ensure the resource exists and is in an
    ACTIVE state."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The unique identifier in the format of Amazon Resource Name (ARN) for the resource couldn't be found."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_arn: NotRequired[str]
