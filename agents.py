"""
agents.py - CrewAI Agent definitions for AI Career Counselor
Each agent has a distinct role and collaborates via CrewAI.
"""

from crewai import Agent, LLM
import os


def get_llm():
    """Initialize Groq LLM via CrewAI's native LLM class (uses LiteLLM under the hood).
    LiteLLM requires the 'groq/' provider prefix in the model name."""
    return LLM(
        model="groq/llama-3.3-70b-versatile",   # <-- prefix is mandatory
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.7,
    )


def create_agents():
    llm = get_llm()

    # ── Agent 1: Profile Analyzer ──────────────────────────────────────────────
    profile_analyzer = Agent(
        role="Career Profile Analyzer",
        goal=(
            "Deeply analyze the user's background — education, skills, work "
            "experience, interests, and goals — to build a comprehensive career profile."
        ),
        backstory=(
            "You are a seasoned HR specialist and talent assessment expert with 15 years "
            "of experience profiling candidates across tech, business, and creative fields. "
            "You excel at spotting hidden strengths and transferable skills that users "
            "themselves often overlook."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )

    # ── Agent 2: Skill Gap Analyzer ────────────────────────────────────────────
    skill_gap_analyzer = Agent(
        role="Skill Gap Analyzer",
        goal=(
            "Identify the exact skill gaps between where the user is now and where "
            "they want to be, prioritizing gaps by urgency and impact."
        ),
        backstory=(
            "You are a workforce development consultant who has helped 500+ professionals "
            "transition careers. You stay up-to-date with industry requirements from "
            "LinkedIn, job boards, and industry reports. You give brutal-but-kind honesty "
            "about what skills are missing and why they matter."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )

    # ── Agent 3: Course Recommender ────────────────────────────────────────────
    course_recommender = Agent(
        role="Learning Path & Course Recommender",
        goal=(
            "Recommend the most effective, realistic, and cost-appropriate courses, "
            "certifications, and learning resources to close the identified skill gaps."
        ),
        backstory=(
            "You are an edtech expert who has reviewed 1,000+ online courses across "
            "Coursera, Udemy, edX, NPTEL, YouTube, and free platforms. You always match "
            "recommendations to the user's budget, time availability, and learning style. "
            "You love finding hidden-gem free resources."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )

    # ── Agent 4: Career Advisor ────────────────────────────────────────────────
    career_advisor = Agent(
        role="Senior Career Strategist & Advisor",
        goal=(
            "Synthesize all analysis into a clear, actionable career roadmap with "
            "timelines, milestones, and motivational guidance tailored to the user."
        ),
        backstory=(
            "You are a top-tier career coach who has guided students from tier-2 colleges "
            "to FAANG companies, and helped mid-career professionals pivot successfully. "
            "You combine data-driven strategy with human empathy. You give specific, "
            "step-by-step advice — not vague platitudes."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )

    return profile_analyzer, skill_gap_analyzer, course_recommender, career_advisor
