import shutil
from pathlib import Path

from arch_doctor.result import CheckResult, Status, Severity

CACHE_DIR = Path("/var/cache/pacman/pkg")
WARN_THRESHOLD_GB = 5
HIGH_THRESHOLD_GB = 10


def _dir_size_bytes(path: Path) -> int:
    total = 0
    for entry in path.rglob("*"):
        if entry.is_file():
            try:
                total += entry.stat().st_size
            except OSError:
                pass
    return total


def check() -> CheckResult:
    """Check the size of the pacman package cache."""
    if not CACHE_DIR.exists():
        return CheckResult(
            name="Package Cache Size",
            status=Status.WARN,
            detail="Cache directory not found",
            severity=Severity.LOW,
        )

    # Prefer shutil.disk_usage-free direct sum since cache is its own thing,
    # but du-style summation is more accurate for a specific subfolder.
    size_bytes = _dir_size_bytes(CACHE_DIR)
    size_gb = size_bytes / (1024 ** 3)

    if size_gb < WARN_THRESHOLD_GB:
        return CheckResult(
            name="Package Cache Size",
            status=Status.OK,
            detail=f"{size_gb:.1f} GB",
        )

    severity = Severity.MEDIUM if size_gb < HIGH_THRESHOLD_GB else Severity.HIGH
    penalty = 5 if size_gb < HIGH_THRESHOLD_GB else 10

    return CheckResult(
        name="Package Cache Size",
        status=Status.WARN,
        detail=f"{size_gb:.1f} GB",
        severity=severity,
        why_it_matters=(
            "Pacman keeps old package versions in its cache. Over time this can "
            "consume significant disk space."
        ),
        recommendation=(
            "Clean old versions with: sudo paccache -r "
            "(or clear everything with: sudo pacman -Scc)"
        ),
        score_penalty=penalty,
    )
