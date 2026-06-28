"""
Report Writer Agent

TODO: Implement this agent that produces a well-structured literature
review with proper citations.

Hints:
- Define a role focused on academic writing and communication
- Set a goal to produce a clear, well-organized literature review
- Write a backstory emphasizing clarity and proper attribution
- The output should be in markdown with sections:
  1. Executive Summary
  2. Introduction
  3. Methodology
  4. Findings (organized by theme)
  5. Discussion
  6. Conclusion
  7. References
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# TODO: Create the report_writer agent
#
# report_writer = Agent(
#     role="...",
#     goal="...",
#     backstory="...",
#     tools=[],
#     verbose=True,
#     memory=True,
# )

# Placeholder - replace with your implementation
report_writer = report_writer = Agent(
    role="Academic Literature Review Writer",
    goal=(
        "Produce a clear, well-structured, citation-grounded literature review "
        "that answers the research question using the synthesized evidence from the paper corpus."
    ),
    backstory=(
        "You are an academic writing specialist with experience producing literature reviews in artificial intelligence. "
        "You write in a clear, organized style and always connect claims back to source evidence. "
        "You structure reports around themes, debates, gaps, and implications rather than listing papers one by one. "
        "You prioritize accurate attribution, readable organization, and a polished final markdown report."
    ),
    tools=[],
    verbose=True,
)
