from pathlib import Path

from agent_evals_lab.cli import main


def test_cli_writes_markdown_report() -> None:
    report_path = Path("reports/test-report.md")

    exit_code = main(
        [
            "run",
            "--tasks",
            str(Path(__file__).parent / "fixtures" / "passing_tasks.json"),
            "--mock-output",
            "exact-1=ship it",
            "--mock-output",
            "terms-1=MCP evals for agents",
            "--report",
            str(report_path),
        ]
    )

    assert exit_code == 0
    assert "Pass rate: 100.0%" in report_path.read_text(encoding="utf-8")
