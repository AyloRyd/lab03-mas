"""Базова лінія: один агент виконує роботу всієї команди за один виклик."""

from google.adk import Agent
from google.adk.models.base_llm import BaseLlm
from pydantic import BaseModel

from .agents import LANGUAGE
from .rules import rules_text
from .schemas import ConsistencyReview, Requirement, TestReview


class SoloResult(BaseModel):
    requirement: Requirement
    consistency_review: ConsistencyReview
    test_review: TestReview


def build_solo_agent(model: BaseLlm | str) -> Agent:
    return Agent(
        name="solo",
        model=model,
        instruction=f"""
You are a whole requirements team of Flanr, a web app for tracking and rating visited cities.
For the feature request:
1) write ONE functional requirement: id FR-<AREA>-<NNN> (AREA from AUTH, PROF, CITY, VIS, RATE,
   LIST, MAP, STAT, SRCH, SOC, PRIV; NNN >= 900), a statement with exactly one MUST/SHOULD/MAY,
   priority, release, rationale, 3-6 Gherkin acceptance criteria ("Given ..., When ..., Then ..."
   on one line each), related business rule IDs and assumptions;
2) as a consistency checker compare it with the business rules below, rate 1-5 and list conflicts;
3) as a test designer rate testability 1-5, list missing cases and 3-6 test cases.
Business rules of Flanr:
{rules_text()}
{LANGUAGE}
""",
        output_schema=SoloResult,
        output_key="solo",
    )
