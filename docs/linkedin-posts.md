# LinkedIn Post Drafts

## Post 1: Launching Agent Evals Lab

I started building Agent Evals Lab: a small eval harness for tool-using AI agents.

Most agent demos show the happy path. I want to test the parts that actually matter in production:

- Does the agent follow instructions?
- Does it respect tool boundaries?
- Does it produce inspectable outputs?
- Can failures be replayed and debugged?

The first version is deliberately simple: JSON tasks, adapter outputs, deterministic scorers, and a Markdown report.

Next I am adding model adapters, tool-use traces, and repo/browser task packs.

GitHub repo soon.

## Post 2: Failure Analysis Angle

The hardest part of building AI agents is not getting one impressive demo.

It is knowing when the agent failed, why it failed, and whether a change made it better or worse.

I built the first version of an eval harness that turns agent behavior into a report:

1. Define a task
2. Run an adapter
3. Score the output
4. Record pass/fail reasons
5. Generate a Markdown report

Simple on purpose. Evals should be easy to inspect before they become complex.

## Post 3: Hybrid Agent / Model Routing Angle

I have been experimenting with a hybrid local-agent architecture that routes work across different models and tools.

The system combines:

- LangGraph-style orchestration
- Model routing for reasoning vs. search vs. drafting
- Local vault search over my Obsidian notes
- Agent workflows for planning, retrieval, and synthesis
- Evaluation hooks so outputs can be tested instead of just trusted

The interesting part is not “one model to rule them all.”

It is learning which model should handle which part of the workflow, and how to measure whether routing actually improves the result.

I am turning this into a public eval + agent-infra project.

## Framing Note

Avoid leading with “uncensored model” in recruiter-facing posts. It can read like jailbreak work even if the underlying project is legitimate.

Better framing:

- local model routing
- controllable model behavior
- open-weight model evaluation
- safety and capability testing
- retrieval-augmented local agent
- hybrid reasoning/search agent

If you mention uncensored behavior, frame it as a safety/evaluation topic:

“I tested open-weight model behavior under different routing and guardrail settings, then used evals to measure instruction following and boundary failures.”
