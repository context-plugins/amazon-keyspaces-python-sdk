from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTableAutoScalingSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTableAutoScalingSettingsError:
    def map(self, status_code: int, content: bytes) -> GetTableAutoScalingSettingsErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_table_auto_scaling_settings_error_mapper: Final[
    ErrorMapper[GetTableAutoScalingSettingsErrorBody]
] = _GetTableAutoScalingSettingsError()
