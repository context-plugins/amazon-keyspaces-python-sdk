from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iterator_description import IteratorDescription, IteratorDescriptionDict
from .record import Record, RecordDict


class GetRecordsOutput(SdkBaseModel):
    change_records: Optional[list[Record]] = Field(default=UNSET, alias="changeRecords")
    """An array of change data records retrieved from the specified shard. Each record represents a single data
    modification (insert, update, or delete) to a row in the Amazon Keyspaces table. Records include the primary key
    columns and information about what data was modified."""

    next_shard_iterator: Optional[str] = Field(default=UNSET, alias="nextShardIterator")
    """The next position in the shard from which to start sequentially reading data records. If null, the shard has been
    closed and the requested iterator will not return any more data."""

    iterator_description: Optional[IteratorDescription] = Field(default=UNSET, alias="iteratorDescription")


class GetRecordsOutputDict(TypedDict):
    change_records: NotRequired[list[RecordDict]]
    next_shard_iterator: NotRequired[str]
    iterator_description: NotRequired[IteratorDescriptionDict]
