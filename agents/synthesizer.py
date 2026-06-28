"""
Synthesizer Agent

TODO: Implement this agent that analyzes collected sources to identify
themes, agreements, contradictions, and gaps in the literature.

Hints:
- Define a role focused on synthesis and analysis
- Set a goal to identify themes, consensus, debates, and gaps
- Write a backstory emphasizing pattern recognition across sources
- This agent primarily reasons - may not need tools
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# TODO: Create the synthesizer agent
#
# synthesizer = Agent(
#     role="...",
#     goal="...",
#     backstory="...",
#     tools=[],
#     verbose=True,
#     memory=True,
# )

# Placeholder - replace with your implementation
synthesizer = synthesizer = Agent(
    role="Literature Synthesizer",
    goal=(
        "Analyze retrieved paper passages to identify major themes, points of consensus, "
        "debates, contradictions, research gaps, and implications for the research question."
    ),
    backstory=(
        "You are an expert literature review analyst with a strong ability to compare ideas across academic sources. "
        "You look for patterns rather than summarizing each source in isolation. "
        "You distinguish between consensus, disagreement, open questions, and unsupported claims. "
        "Your synthesis prepares the report writer to produce a structured, evidence-grounded literature review."
    ),
    tools=[],
    verbose=True,
)
