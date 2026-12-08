from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PointInTimeRecovery(SdkBaseModel):
    status: str
    """The options are: status=ENABLED status=DISABLED"""


class PointInTimeRecoveryDict(TypedDict):
    status: str
