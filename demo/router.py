"""Deterministic $0-first tier router demo.

No network calls, no secrets, no model calls. The point is the policy:
use the cheapest route that can meet the quality and risk bar.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    difficulty: int  # 1-5
    risk: int  # 1-5
    needs_fresh_evidence: bool = False
    public_or_financial: bool = False


def route(task: Task) -> str:
    """Return the recommended tier for a task."""
    if task.public_or_financial or task.risk >= 5:
        return "tier-3-human-gate"
    if task.difficulty >= 5 or (task.difficulty >= 4 and task.risk >= 4):
        return "tier-2-paid-subtask"
    if task.difficulty >= 3 or task.needs_fresh_evidence:
        return "tier-1-free-model"
    return "tier-0-deterministic"


if __name__ == "__main__":
    examples = [
        Task(difficulty=1, risk=1),
        Task(difficulty=3, risk=2, needs_fresh_evidence=True),
        Task(difficulty=5, risk=3),
        Task(difficulty=2, risk=5, public_or_financial=True),
    ]
    for example in examples:
        print(example, "->", route(example))
