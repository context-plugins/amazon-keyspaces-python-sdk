from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str
    """The key of the tag. Tag keys are case sensitive. Each Amazon Keyspaces resource can only have up to one tag with
    the same key. If you try to add an existing tag (same key), the existing tag value will be updated to the new
    value."""

    value: str
    """The value of the tag. Tag values are case-sensitive and can be null."""


class TagModelDict(TypedDict):
    key: str
    value: str
