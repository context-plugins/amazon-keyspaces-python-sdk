from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PointInTimeRecoverySummary(SdkBaseModel):
    status: str
    """Shows if point-in-time recovery is enabled or disabled for the specified table."""

    earliest_restorable_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="earliestRestorableTimestamp")
    """Specifies the earliest possible restore point of the table in ISO 8601 format."""


class PointInTimeRecoverySummaryDict(TypedDict):
    status: str
    earliest_restorable_timestamp: NotRequired[RFC3339DateTime]
