from __future__ import annotations

import json
from pathlib import Path

from agent_evals_lab.adapters import AgentAdapter
from agent_evals_lab.models import EvalCaseResult, EvalSuiteResult, EvalTask
from agent_evals_lab.scorers import score_output


def load_tasks(path: Path) -> list[EvalTask]:
    raw_tasks = json.loads(path.read_text(encoding="utf-8"))
    tasks: list[EvalTask] = []
    for raw in raw_tasks:
        tasks.append(
            EvalTask(
                task_id=str(raw["id"]),
                prompt=str(raw["prompt"]),
                expect=dict(raw["expect"]),
            )
        )
    return tasks


def run_eval_suite(tasks_path: Path, adapter: AgentAdapter) -> EvalSuiteResult:
    cases: list[EvalCaseResult] = []
    for task in load_tasks(tasks_path):
        output = adapter.run(task)
        passed, reason = score_output(output, task.expect)
        cases.append(
            EvalCaseResult(
                task_id=task.task_id,
                passed=passed,
                reason=reason,
                prompt=task.prompt,
                output=output,
            )
        )

    passed_count = sum(1 for case in cases if case.passed)
    return EvalSuiteResult(total=len(cases), passed=passed_count, cases=cases)
