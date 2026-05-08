from pathlib import Path

from agent_evals_lab.adapters import EchoAdapter
from agent_evals_lab.runner import run_eval_suite

FIXTURES = Path(__file__).parent / "fixtures"


def test_runner_scores_exact_match_and_required_terms() -> None:
    result = run_eval_suite(
        FIXTURES / "passing_tasks.json",
        EchoAdapter({"exact-1": "ship it", "terms-1": "MCP evals for agents"}),
    )

    assert result.total == 2
    assert result.passed == 2
    assert result.pass_rate == 1.0
    assert [case.task_id for case in result.cases] == ["exact-1", "terms-1"]


def test_runner_records_failures_with_reason() -> None:
    result = run_eval_suite(FIXTURES / "failing_tasks.json", EchoAdapter({"failure-1": "agent infra"}))

    assert result.total == 1
    assert result.passed == 0
    assert result.cases[0].passed is False
    assert "Missing required terms" in result.cases[0].reason
