from __future__ import annotations

import argparse
from pathlib import Path

from agent_evals_lab.adapters import EchoAdapter
from agent_evals_lab.report import render_markdown_report
from agent_evals_lab.runner import run_eval_suite


def parse_mock_outputs(values: list[str]) -> dict[str, str]:
    outputs: dict[str, str] = {}
    for value in values:
        if "=" not in value:
            raise ValueError(f"Mock output must use task_id=output format: {value}")
        task_id, output = value.split("=", 1)
        outputs[task_id] = output
    return outputs


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run small, inspectable AI agent eval suites.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run an eval suite")
    run_parser.add_argument("--tasks", required=True, type=Path, help="Path to a JSON task suite")
    run_parser.add_argument(
        "--mock-output",
        action="append",
        default=[],
        help="Mock adapter output in task_id=output format. Repeat for multiple tasks.",
    )
    run_parser.add_argument("--report", type=Path, help="Optional Markdown report output path")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "run":
        adapter = EchoAdapter(parse_mock_outputs(args.mock_output))
        result = run_eval_suite(args.tasks, adapter)
        report = render_markdown_report(result)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(report, encoding="utf-8")
        else:
            print(report, end="")
        return 0 if result.failed == 0 else 1

    raise ValueError(f"Unsupported command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
