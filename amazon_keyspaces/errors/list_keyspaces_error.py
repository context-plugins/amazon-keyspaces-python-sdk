from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListKeyspacesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListKeyspacesError:
    def map(self, status_code: int, content: bytes) -> ListKeyspacesErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_keyspaces_error_mapper: Final[ErrorMapper[ListKeyspacesErrorBody]] = _ListKeyspacesError()
