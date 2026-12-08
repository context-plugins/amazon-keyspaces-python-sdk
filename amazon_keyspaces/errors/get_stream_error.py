from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetStreamError:
    def map(self, status_code: int, content: bytes) -> GetStreamErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_stream_error_mapper: Final[ErrorMapper[GetStreamErrorBody]] = _GetStreamError()
