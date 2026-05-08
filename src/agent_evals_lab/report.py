from __future__ import annotations

from agent_evals_lab.models import EvalSuiteResult


def render_markdown_report(result: EvalSuiteResult) -> str:
    lines = [
        "# Agent Eval Report",
        "",
        f"Total: {result.total}",
        f"Passed: {result.passed}",
        f"Failed: {result.failed}",
        f"Pass rate: {result.pass_rate * 100:.1f}%",
        "",
        "| Task | Status | Reason |",
        "| --- | --- | --- |",
    ]

    for case in result.cases:
        status = "pass" if case.passed else "fail"
        reason = case.reason.replace("|", "\\|")
        lines.append(f"| {case.task_id} | {status} | {reason} |")

    return "\n".join(lines) + "\n"
