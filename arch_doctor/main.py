from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from arch_doctor.checks import internet, orphans, cache, services, disk
from arch_doctor.result import Status

console = Console()

CHECKS = [internet, orphans, cache, services, disk]

STATUS_ICON = {
    Status.OK: "[green]✓[/green]",
    Status.WARN: "[yellow]⚠[/yellow]",
    Status.FAIL: "[red]✗[/red]",
}


def run_checks() -> list:
    return [module.check() for module in CHECKS]


def compute_score(results: list) -> int:
    score = 100
    for r in results:
        score -= r.score_penalty
    return max(score, 0)


def score_label(score: int) -> str:
    if score >= 95:
        return "Excellent"
    if score >= 90:
        return "Healthy"
    if score >= 80:
        return "Good"
    if score >= 70:
        return "Needs Attention"
    if score >= 50:
        return "Poor"
    return "Critical"


def print_report(results: list) -> None:
    table = Table(show_header=False, box=None, padding=(0, 1))
    for r in results:
        icon = STATUS_ICON[r.status]
        table.add_row(icon, r.name, r.detail)

    console.print(Panel(table, title="System Health", border_style="cyan"))

    warnings = [r for r in results if r.status != Status.OK]
    if warnings:
        console.print("\n[bold]Recommendations[/bold]")
        for r in warnings:
            console.print(f"  • [bold]{r.name}[/bold] ({r.severity.value}): {r.recommendation}")

    score = compute_score(results)
    label = score_label(score)
    console.print(f"\n[bold]Overall Health[/bold]: {score}/100 — {label}\n")


def main() -> int:
    console.print("[bold cyan]Scanning system...[/bold cyan]\n")
    results = run_checks()
    print_report(results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
