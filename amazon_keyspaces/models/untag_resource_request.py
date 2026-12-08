from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Keyspaces resource that the tags will be removed from. This value is an Amazon Resource Name (ARN)."""

    tags: list[TagModel]
    """A list of existing tags to be removed from the Amazon Keyspaces resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
