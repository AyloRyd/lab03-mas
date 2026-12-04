"""Модульні тести детермінованих функцій."""

from app.nodes import format_issues, render_report
from tests.fixtures import APPROVE, CONS, GOOD, TESTS


def test_good_requirement_has_no_issues():
    assert format_issues(GOOD) == []


def test_format_issues_detected():
    bad = {
        **GOOD,
        "id": "FR-XYZ-1",
        "statement": "Система MUST і SHOULD щось робити.",
        "acceptance_criteria": ["Given a, Then b"],
        "related_rules": ["BR-404"],
    }
    issues = " ".join(format_issues(bad))
    assert "FR-<AREA>-<NNN>" in issues
    assert "рівно одне ключове слово" in issues
    assert "3-6 критеріїв" in issues
    assert "Given/When/Then" in issues
    assert "BR-404" in issues


def test_report_contains_sections():
    state = {
        "requirement": GOOD,
        "consistency_review": CONS,
        "test_review": TESTS,
        "verdict": APPROVE,
        "drafts": 1,
        "stop_reason": "approved",
    }
    report = render_report(state)
    assert report.startswith("#### FR-LIST-901")
    assert "**Критерії приймання**" in report and "APPROVE після 1 чернеток" in report


def test_english_requirement_is_sent_back():
    english = {
        **GOOD,
        "statement": "The system MUST show the community rating on the city page.",
        "acceptance_criteria": [
            "Given a city page, When a user opens it, Then the rating is shown"
        ]
        * 3,
    }
    assert any("українською" in i for i in format_issues(english))
    assert not any("українською" in i for i in format_issues(GOOD))
