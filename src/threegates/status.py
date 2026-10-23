"""The three-state status model (statistical contract §4).

Every gate result, every pairwise comparison and the audit as a whole
carries one of these statuses as a machine-readable enum value.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Status(str, Enum):
    SUPPORTED = "Supported"
    QUALIFIED = "Qualified"
    NOT_ASSESSABLE = "Not Assessable"

    def __str__(self) -> str:  # pragma: no cover - trivial
        return self.value


# Severity order: the worst status wins when aggregating.
_SEVERITY = {Status.SUPPORTED: 0, Status.QUALIFIED: 1, Status.NOT_ASSESSABLE: 2}


def worst(*statuses: Status) -> Status:
    """Return the most severe of the given statuses."""
    return max(statuses, key=lambda s: _SEVERITY[s])


@dataclass
class Note:
    """A load- or analysis-time remark. ``level`` is error | warning | info."""

    level: str
    message: str

    def to_dict(self) -> dict:
        return {"level": self.level, "message": self.message}
