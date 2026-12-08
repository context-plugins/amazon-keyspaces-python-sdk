from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteTypeErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_type_error_mapper: Final[ErrorMapper[DeleteTypeErrorBody]] = _DeleteTypeError()
