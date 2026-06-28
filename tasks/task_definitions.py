"""
Task Definitions for Research Crew

TODO: Define the four sequential tasks:
1. Query Expansion - Break down the research question
2. Source Hunting - Search the paper corpus
3. Synthesis - Analyze and synthesize findings
4. Report Writing - Generate the literature review

Each task should:
- Have a clear description telling the agent what to do
- Specify the agent responsible
- Define expected_output format
- Use context parameter to pass information between tasks
"""

from crewai import Task
from agents import query_expander, source_hunter, synthesizer, report_writer


def create_research_tasks(research_question: str) -> list[Task]:
    """
    Create the task pipeline for a research question.

    Args:
        research_question: The user's research question

    Returns:
        List of 4 tasks in execution order

    TODO: Implement the four tasks below
    """

     # =========================================
    # Task 1: Query Expansion
    # =========================================
    expand_task = Task(
        description=(
            f"Research question: {research_question}\n\n"
            "Break this broad research question into a practical search strategy for a literature review. "
            "Identify 4-6 sub-questions, key concepts, synonyms, related terms, and likely paper categories to search. "
            "The output should help the Source Hunter retrieve relevant evidence from the curated AI agent paper corpus."
        ),
        agent=query_expander,
        expected_output=(
            "A structured search strategy with:\n"
            "- Restated research question\n"
            "- 4-6 focused sub-questions\n"
            "- Keyword groups and synonyms\n"
            "- Search angles or themes to investigate\n"
            "- Notes on what kinds of evidence would be useful"
        ),
    )

    # =========================================
    # Task 2: Source Hunting
    # =========================================
    search_task = Task(
        description=(
            "Use the query expansion strategy to search the paper corpus with the search_papers tool. "
            "Find 8-12 highly relevant passages that help answer the research question. "
            "Search from multiple angles rather than relying on a single query. "
            "Preserve paper names, citation details, and why each passage is relevant."
        ),
        agent=source_hunter,
        context=[expand_task],
        expected_output=(
            "A source evidence brief with 8-12 retrieved passages. For each passage include:\n"
            "- Paper/source name\n"
            "- Relevant quote or detailed paraphrase\n"
            "- Why it matters for the research question\n"
            "- Any citation details available"
        ),
    )

    # =========================================
    # Task 3: Synthesis
    # =========================================
    synthesis_task = Task(
        description=(
            "Analyze the query strategy and retrieved source evidence. "
            "Identify the major themes, areas of agreement, debates, contradictions, limitations, and research gaps. "
            "Do not simply summarize each paper one by one. Instead, synthesize patterns across the sources."
        ),
        agent=synthesizer,
        context=[expand_task, search_task],
        expected_output=(
            "A synthesis memo organized by theme, including:\n"
            "- Major themes across the literature\n"
            "- Points of consensus\n"
            "- Debates or contradictions\n"
            "- Research gaps or limitations\n"
            "- Implications for answering the research question"
        ),
    )

    # =========================================
    # Task 4: Report Writing
    # =========================================
    report_task = Task(
        description=(
            f"Write a structured literature review answering this research question: {research_question}\n\n"
            "Use the query strategy, source evidence, and synthesis memo as context. "
            "The review must be grounded in the retrieved paper corpus and include citations or source references. "
            "Write in markdown with clear section headings."
        ),
        agent=report_writer,
        context=[expand_task, search_task, synthesis_task],
        expected_output=(
            "A complete markdown literature review with these sections:\n"
            "1. Executive Summary\n"
            "2. Introduction\n"
            "3. Methodology\n"
            "4. Findings by Theme\n"
            "5. Discussion\n"
            "6. Conclusion\n"
            "7. References"
        ),
    )

    return [expand_task, search_task, synthesis_task, report_task]
