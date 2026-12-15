from router import Task, route


def test_simple_task_uses_deterministic_tier():
    assert route(Task(difficulty=1, risk=1)) == "tier-0-deterministic"


def test_research_task_uses_free_model_tier():
    assert route(Task(difficulty=3, risk=2, needs_fresh_evidence=True)) == "tier-1-free-model"


def test_hard_task_escalates_to_paid_subtask():
    assert route(Task(difficulty=5, risk=3)) == "tier-2-paid-subtask"


def test_public_or_financial_task_requires_human_gate():
    assert route(Task(difficulty=2, risk=5, public_or_financial=True)) == "tier-3-human-gate"
