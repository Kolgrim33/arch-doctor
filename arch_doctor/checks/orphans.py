import subprocess

from arch_doctor.result import CheckResult, Status, Severity


def check() -> CheckResult:
    """Count orphan packages via `pacman -Qdtq`."""
    try:
        result = subprocess.run(
            ["pacman", "-Qdtq"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        # pacman -Qdtq exits 1 with empty output when there are no orphans
        orphans = [line for line in result.stdout.splitlines() if line.strip()]
        count = len(orphans)

        if count == 0:
            return CheckResult(
                name="Orphan Packages",
                status=Status.OK,
                detail="No orphan packages",
            )

        severity = Severity.LOW if count < 10 else Severity.MEDIUM
        penalty = min(count // 2, 10)

        return CheckResult(
            name="Orphan Packages",
            status=Status.WARN,
            detail=f"{count} orphan package(s) found",
            severity=severity,
            why_it_matters=(
                "Orphan packages were installed as dependencies but are no longer "
                "required by anything. They take up disk space and clutter your system."
            ),
            recommendation="Remove them with: sudo pacman -Rns $(pacman -Qdtq)",
            score_penalty=penalty,
        )
    except FileNotFoundError:
        return CheckResult(
            name="Orphan Packages",
            status=Status.FAIL,
            detail="pacman not found (is this Arch Linux?)",
            severity=Severity.HIGH,
        )
    except subprocess.TimeoutExpired:
        return CheckResult(
            name="Orphan Packages",
            status=Status.FAIL,
            detail="Check timed out",
            severity=Severity.MEDIUM,
        )
