from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RestoreTableResponse(SdkBaseModel):
    restored_table_arn: str = Field(alias="restoredTableARN")
    """The Amazon Resource Name (ARN) of the restored table."""


class RestoreTableResponseDict(TypedDict):
    restored_table_arn: str
