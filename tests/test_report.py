from agent_evals_lab.models import EvalCaseResult, EvalSuiteResult
from agent_evals_lab.report import render_markdown_report


def test_markdown_report_includes_summary_and_failures() -> None:
    result = EvalSuiteResult(
        total=2,
        passed=1,
        cases=[
            EvalCaseResult("task-a", True, "pass", "expected", "expected"),
            EvalCaseResult("task-b", False, "Missing required terms: MCP", "prompt", "nope"),
        ],
    )

    report = render_markdown_report(result)

    assert "# Agent Eval Report" in report
    assert "Pass rate: 50.0%" in report
    assert "| task-b | fail | Missing required terms: MCP |" in report
