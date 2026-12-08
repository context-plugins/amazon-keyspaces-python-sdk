from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShardIteratorType(str, Enum):
    """Determines how the shard iterator is positioned. Must be one of the following: TRIM_HORIZON - Start reading at
    the last untrimmed record in the shard, which is the oldest data record in the shard. AT_SEQUENCE_NUMBER - Start
    reading exactly from the specified sequence number. AFTER_SEQUENCE_NUMBER - Start reading right after the specified
    sequence number. LATEST - Start reading just after the most recent record in the shard, so that you always read the
    most recent data."""

    TRIM_HORIZON = "TRIM_HORIZON"
    LATEST = "LATEST"
    AT_SEQUENCE_NUMBER = "AT_SEQUENCE_NUMBER"
    AFTER_SEQUENCE_NUMBER = "AFTER_SEQUENCE_NUMBER"

    __str__ = str.__str__


ShardIteratorTypeOrStr: TypeAlias = Annotated[ShardIteratorType | str, open_enum_validator(ShardIteratorType)]
