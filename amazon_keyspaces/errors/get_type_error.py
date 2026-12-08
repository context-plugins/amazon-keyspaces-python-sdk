from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTypeError:
    def map(self, status_code: int, content: bytes) -> GetTypeErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_type_error_mapper: Final[ErrorMapper[GetTypeErrorBody]] = _GetTypeError()
