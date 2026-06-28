import shutil

from arch_doctor.result import CheckResult, Status, Severity

WARN_PERCENT = 85
HIGH_PERCENT = 95


def _usage_percent(path: str) -> float:
    usage = shutil.disk_usage(path)
    return (usage.used / usage.total) * 100


def check() -> CheckResult:
    """Check disk usage percentage on the root partition."""
    try:
        percent = _usage_percent("/")
    except OSError as e:
        return CheckResult(
            name="Disk Space",
            status=Status.FAIL,
            detail=f"Could not check disk usage: {e}",
            severity=Severity.MEDIUM,
        )

    if percent < WARN_PERCENT:
        return CheckResult(
            name="Disk Space",
            status=Status.OK,
            detail=f"{percent:.0f}% used",
        )

    severity = Severity.MEDIUM if percent < HIGH_PERCENT else Severity.HIGH
    penalty = 8 if percent < HIGH_PERCENT else 15

    return CheckResult(
        name="Disk Space",
        status=Status.WARN,
        detail=f"{percent:.0f}% used",
        severity=severity,
        why_it_matters=(
            "Running low on disk space can cause package installs, updates, and "
            "even normal system operation to fail unexpectedly."
        ),
        recommendation="Free up space: clear the package cache, remove orphans, or check large files with: du -sh /* | sort -h",
        score_penalty=penalty,
    )
