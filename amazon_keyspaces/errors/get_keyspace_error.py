from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetKeyspaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetKeyspaceError:
    def map(self, status_code: int, content: bytes) -> GetKeyspaceErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_keyspace_error_mapper: Final[ErrorMapper[GetKeyspaceErrorBody]] = _GetKeyspaceError()
