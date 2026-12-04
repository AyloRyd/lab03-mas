"""Тести оркестрації графа на підмінній моделі."""

import asyncio

from app.agent import build_workflow
from app.nodes import MAX_DRAFTS
from run_cli import run_once
from tests.fixtures import (
    ANALYST,
    APPROVE,
    CONS,
    CONSISTENCY,
    GOOD,
    LEAD,
    REQUEST,
    REVISE,
    TESTER,
    TESTS,
)
from tests.scripted import ScriptedLlm


def run(script):
    model = ScriptedLlm(model="scripted", script=script, calls=[], instructions=[])
    return asyncio.run(run_once(build_workflow(model), REQUEST)), model


def test_approved_on_first_round():
    result, model = run(
        {ANALYST: [GOOD], CONSISTENCY: [CONS], TESTER: [TESTS], LEAD: [APPROVE]}
    )
    state = result["state"]
    assert state["stop_reason"] == "approved" and state["drafts"] == 1
    assert "#### FR-LIST-901" in state["report"]
    assert sorted(model.calls) == sorted([ANALYST, CONSISTENCY, TESTER, LEAD])


def test_revise_loop_then_approve():
    result, model = run(
        {
            ANALYST: [GOOD, GOOD],
            CONSISTENCY: [CONS],
            TESTER: [TESTS],
            LEAD: [REVISE, APPROVE],
        }
    )
    assert result["state"]["drafts"] == 2
    assert model.calls.count(ANALYST) == 2


def test_loop_is_bounded():
    result, model = run(
        {ANALYST: [GOOD], CONSISTENCY: [CONS], TESTER: [TESTS], LEAD: [REVISE]}
    )
    assert result["state"]["stop_reason"] == "max_drafts"
    assert model.calls.count(LEAD) == MAX_DRAFTS


def test_bad_format_goes_back_without_reviewers():
    bad = {**GOOD, "id": "REQ-1", "acceptance_criteria": ["без структури"]}
    result, model = run(
        {ANALYST: [bad, GOOD], CONSISTENCY: [CONS], TESTER: [TESTS], LEAD: [APPROVE]}
    )
    assert model.calls[:2] == [ANALYST, ANALYST]
    assert result["state"]["stop_reason"] == "approved"


def test_short_request_is_rejected_without_llm():
    model = ScriptedLlm(model="scripted", script={}, calls=[])
    result = asyncio.run(run_once(build_workflow(model), "карта"))
    assert model.calls == []
    assert any("Запит відхилено" in r["text"] for r in result["trace"])


def test_invented_rule_in_review_is_not_counted():
    cons = {
        "consistency": 3,
        "conflicts": [
            {"rule_id": "BR-004", "problem": "p", "fix": "f"},
            {"rule_id": "BR-999", "problem": "вигаданий", "fix": "f"},
        ],
    }
    result, _ = run(
        {ANALYST: [GOOD], CONSISTENCY: [cons], TESTER: [TESTS], LEAD: [APPROVE]}
    )
    assert result["state"]["real_conflicts"] == 1


def test_revision_keeps_original_request():
    """Регресія: на повторній чернетці аналітик має бачити початковий запит, а не лише вердикт."""
    _result, model = run(
        {
            ANALYST: [GOOD, GOOD],
            CONSISTENCY: [CONS],
            TESTER: [TESTS],
            LEAD: [REVISE, APPROVE],
        }
    )
    analyst_prompts = [
        i for c, i in zip(model.calls, model.instructions, strict=True) if c == ANALYST
    ]
    assert len(analyst_prompts) == 2
    assert all(REQUEST in prompt for prompt in analyst_prompts)
    assert "врахуй BR-004" in analyst_prompts[1]
