from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from agent_evals_lab.models import EvalTask


class AgentAdapter(Protocol):
    def run(self, task: EvalTask) -> str:
        """Return the agent output for one eval task."""


@dataclass(frozen=True)
class EchoAdapter:
    outputs_by_task_id: dict[str, str]

    def run(self, task: EvalTask) -> str:
        return self.outputs_by_task_id.get(task.task_id, "")
