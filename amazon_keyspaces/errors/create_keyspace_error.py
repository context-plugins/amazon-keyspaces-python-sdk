from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateKeyspaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateKeyspaceError:
    def map(self, status_code: int, content: bytes) -> CreateKeyspaceErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_keyspace_error_mapper: Final[ErrorMapper[CreateKeyspaceErrorBody]] = _CreateKeyspaceError()
