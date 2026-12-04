# ruff: noqa
"""Мультиагентна система «Команда специфікації вимоги Flanr» на графі ADK 2.x."""

import os

from dotenv import load_dotenv

from google.adk import Workflow
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.models.base_llm import BaseLlm
from google.adk.workflow import JoinNode
from google.genai import types

from .agents import build_agents
from .nodes import format_check, gate, intake, publish, reject

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


def build_workflow(model: BaseLlm | str) -> Workflow:
    a = build_agents(model)
    reviews = JoinNode(name="reviews")  # чекає на обидві паралельні гілки
    return Workflow(
        name="req_team",
        max_concurrency=2,  # не більше двох агентів одночасно
        edges=[
            ("START", intake),
            (intake, {"ok": a["analyst"], "reject": reject}),
            (a["analyst"], format_check),
            (
                format_check,
                {"ok": (a["consistency"], a["tester"]), "fix": a["analyst"]},
            ),
            (a["consistency"], reviews),
            (a["tester"], reviews),
            (reviews, a["lead"], gate),
            (gate, {"revise": a["analyst"], "publish": publish}),
        ],
    )


root_agent = build_workflow(
    Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(
            attempts=8, initial_delay=3.0, max_delay=40.0
        ),
    )
)
app = App(root_agent=root_agent, name="app")
