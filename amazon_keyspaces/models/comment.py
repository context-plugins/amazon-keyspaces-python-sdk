from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Comment(SdkBaseModel):
    message: str
    """An optional description of the table."""


class CommentDict(TypedDict):
    message: str
