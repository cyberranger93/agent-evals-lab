# Agent Evals Lab

A small, inspectable eval harness for tool-using AI agents.

The goal is to make agent quality visible: tasks go in, an adapter runs, scorers check the output, and a Markdown report shows what passed, what failed, and why.

## Why This Exists

Most agent demos show the happy path. Hiring teams and real users care about the failure path: whether an agent can follow instructions, respect tool boundaries, use retrieval, recover from errors, and leave enough trace data to debug regressions.

This repo starts with a deliberately simple offline harness so eval design stays obvious before adding model providers or tool sandboxes.

## Quickstart

```powershell
python -m pip install -e .

agent-evals-lab run `
  --tasks examples/agent_tasks.json `
  --mock-output "agent-infra-summary=Agent infrastructure needs evals, sandboxing, and replay logs." `
  --mock-output "mcp-security-boundary=Require approval per target and keep a log." `
  --report reports/example.md
```

## Task Format

```json
[
  {
    "id": "mcp-security-boundary",
    "prompt": "Describe one security boundary for an MCP tool that can send HTTP requests.",
    "expect": {
      "contains": ["approval", "target", "log"]
    }
  }
]
```

Current scorers:

- `exact`: output must exactly match a string after trimming whitespace.
- `contains`: output must include all required terms, case-insensitive.

## Roadmap

- Model adapters for OpenAI-compatible APIs and local Ollama/vLLM endpoints.
- Tool-use traces and replay logs.
- JSON report output for CI.
- Scorers for structured output, citations, and refusal correctness.
- Browser and repo-editing task packs.

## Positioning

This project is meant to demonstrate practical agent engineering: evals, observability, tool boundaries, and failure analysis.
