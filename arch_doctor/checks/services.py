import subprocess

from arch_doctor.result import CheckResult, Status, Severity


def check() -> CheckResult:
    """List failed systemd services via `systemctl --failed`."""
    try:
        result = subprocess.run(
            ["systemctl", "--failed", "--no-legend", "--plain"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        failed = [line for line in result.stdout.splitlines() if line.strip()]
        count = len(failed)

        if count == 0:
            return CheckResult(
                name="Systemd Services",
                status=Status.OK,
                detail="No failed services",
            )

        names = ", ".join(line.split()[0] for line in failed[:5])

        return CheckResult(
            name="Systemd Services",
            status=Status.WARN,
            detail=f"{count} failed service(s): {names}",
            severity=Severity.MEDIUM,
            why_it_matters=(
                "A failed service may mean a part of your system isn't working as "
                "expected (e.g. networking, audio, or a background daemon)."
            ),
            recommendation="Inspect with: systemctl status <service-name>",
            score_penalty=min(count * 3, 15),
        )
    except FileNotFoundError:
        return CheckResult(
            name="Systemd Services",
            status=Status.FAIL,
            detail="systemctl not found",
            severity=Severity.HIGH,
        )
