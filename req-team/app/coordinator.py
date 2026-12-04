"""Просунуто: та сама задача як LLM-координатор з експертами (sub_agents)."""

from google.adk import Agent
from google.adk.models.base_llm import BaseLlm

from .agents import LANGUAGE, build_agents


def build_coordinator(model: BaseLlm | str) -> Agent:
    a = build_agents(model)
    experts = []
    for key in ("analyst", "consistency", "tester"):
        agent = a[key]
        agent.mode = "single_turn"  # повертає керування одразу після відповіді
        experts.append(agent)
    return Agent(
        name="coordinator",
        model=model,
        instruction=f"""
You coordinate a requirements team of Flanr. For the feature request call
requirements_analyst first, then consistency_checker and test_designer on its result.
If a reviewer reports a conflict or testability below 4, call requirements_analyst once
more with the comments. Then summarise the final requirement for the user.
{LANGUAGE}
""",
        sub_agents=experts,
    )
