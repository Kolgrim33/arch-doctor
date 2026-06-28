from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    OK = "ok"
    WARN = "warn"
    FAIL = "fail"


class Severity(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


@dataclass
class CheckResult:
    name: str               # e.g. "Orphan Packages"
    status: Status
    detail: str             # e.g. "8 orphan packages found"
    severity: Severity = Severity.LOW
    why_it_matters: str = ""
    recommendation: str = ""
    score_penalty: int = 0  # how many points this deducts from the health score
