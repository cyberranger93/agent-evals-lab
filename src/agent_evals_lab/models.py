from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvalTask:
    task_id: str
    prompt: str
    expect: dict[str, object]


@dataclass(frozen=True)
class EvalCaseResult:
    task_id: str
    passed: bool
    reason: str
    prompt: str
    output: str


@dataclass(frozen=True)
class EvalSuiteResult:
    total: int
    passed: int
    cases: list[EvalCaseResult]

    @property
    def failed(self) -> int:
        return self.total - self.passed

    @property
    def pass_rate(self) -> float:
        if self.total == 0:
            return 0.0
        return self.passed / self.total
