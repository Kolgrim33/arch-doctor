import socket

from arch_doctor.result import CheckResult, Status, Severity


def check() -> CheckResult:
    """Check basic internet connectivity by attempting a DNS + socket connection."""
    try:
        socket.create_connection(("archlinux.org", 443), timeout=5)
        return CheckResult(
            name="Internet Connection",
            status=Status.OK,
            detail="Connected",
        )
    except OSError:
        return CheckResult(
            name="Internet Connection",
            status=Status.FAIL,
            detail="No internet connection detected",
            severity=Severity.HIGH,
            why_it_matters="Most system maintenance (updates, mirror syncing, AUR builds) requires internet access.",
            recommendation="Check your network connection or Wi-Fi/Ethernet settings.",
            score_penalty=15,
        )
