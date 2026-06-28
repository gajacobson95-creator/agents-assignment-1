"""
Source Hunter Agent

TODO: Implement this agent that searches the curated paper corpus
to find relevant passages for each sub-question in the query strategy.

Hints:
- This agent MUST use the search_papers tool from tools.paper_rag_tool
- Define a role focused on investigation and source discovery
- Set a goal to find 8-12 relevant passages
- Write a backstory emphasizing thoroughness and not stopping at first results
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools.paper_rag_tool import search_papers

# TODO: Create the source_hunter agent
#
# source_hunter = Agent(
#     role="...",
#     goal="...",
#     backstory="...",
#     tools=[search_papers],  # This tool is required!
#     verbose=True,
#     memory=True,
# )

# Placeholder - replace with your implementation
source_hunter = Agent(
    role="Source Hunter",
    goal=(
        "Search the curated AI agent paper corpus to find 8-12 highly relevant "
        "passages that answer the expanded research sub-questions."
    ),
    backstory=(
        "You are a meticulous academic source investigator. "
        "You specialize in finding strong evidence across a research corpus rather than relying on the first result. "
        "You search from multiple angles, compare passages across papers, and prioritize sources that directly support the research question. "
        "You avoid unsupported claims and clearly preserve citation details for downstream synthesis."
    ),
    tools=[search_papers],
    verbose=True,
)
