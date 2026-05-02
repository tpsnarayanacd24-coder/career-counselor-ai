"""
tasks.py - CrewAI Task definitions for AI Career Counselor
Tasks are chained so each agent builds on the previous agent's output.
"""

from crewai import Task


def create_tasks(agents, user_input: str, memory_context: str = ""):
    profile_analyzer, skill_gap_analyzer, course_recommender, career_advisor = agents

    # Prepend memory context if it exists (enables follow-up queries)
    context_block = ""
    if memory_context.strip():
        context_block = f"""
=== PREVIOUS CONVERSATION CONTEXT ===
{memory_context}
=====================================

Use the above context to understand follow-up or refinement requests.
"""

    # ── Task 1: Profile Analysis ───────────────────────────────────────────────
    task_profile = Task(
        description=f"""
{context_block}
Analyze the following user input and extract a comprehensive career profile:

USER INPUT:
{user_input}

Your analysis must include:
1. **Current State**: Education level, field of study, years of experience
2. **Technical Skills**: List all mentioned or inferable technical skills
3. **Soft Skills**: Communication, leadership, problem-solving, etc.
4. **Career Goals**: What the user wants to achieve (short-term & long-term)
5. **Strengths**: Top 3-5 standout qualities
6. **Background Summary**: A 2-3 sentence professional summary

Format your output clearly with headers and bullet points.
""",
        expected_output=(
            "A structured career profile with sections: Current State, Technical Skills, "
            "Soft Skills, Career Goals, Strengths, and Background Summary."
        ),
        agent=profile_analyzer,
    )

    # ── Task 2: Skill Gap Analysis ─────────────────────────────────────────────
    task_skill_gap = Task(
        description=f"""
{context_block}
Based on the career profile from the Profile Analyzer and the user's goals,
identify skill gaps. User input for context: {user_input}

Your output must include:
1. **Target Role(s)**: 2-3 specific roles the user should aim for
2. **Critical Gaps** (must-fix): Skills absolutely required for target role
3. **Important Gaps** (should-fix): Skills that significantly boost chances
4. **Nice-to-have**: Bonus skills that differentiate candidates
5. **Timeline Estimate**: Realistic time to close critical gaps
6. **Current Competitive Standing**: How competitive is the user right now (honest assessment)

Be specific. Name actual technologies, tools, frameworks, or concepts.
""",
        expected_output=(
            "A prioritized skill gap report with Target Roles, Critical/Important/Nice-to-have "
            "gaps, timeline estimate, and competitive standing."
        ),
        agent=skill_gap_analyzer,
        context=[task_profile],
    )

    # ── Task 3: Course Recommendations ────────────────────────────────────────
    task_courses = Task(
        description=f"""
{context_block}
Based on the skill gaps identified, recommend a specific learning path.
User context: {user_input}

For EACH critical and important gap, recommend:
1. **Best Paid Course**: Platform, course name, approximate cost, duration
2. **Best Free Alternative**: YouTube channel, documentation, free platform
3. **Certification** (if applicable): Relevant industry certifications

Also provide:
- **Priority Order**: Which to learn first, second, third
- **Weekly Time Commitment**: Realistic hours per week for a working student
- **Quick Wins**: 1-2 things the user can learn/do in the next 7 days
- **Total Learning Roadmap**: Month-by-month breakdown (3-6 months)

Favor NPTEL, Coursera free audit, YouTube, and official docs for cost-conscious students.
""",
        expected_output=(
            "A structured learning roadmap with specific course names, platforms, costs, "
            "free alternatives, priority order, weekly commitment, and a month-by-month plan."
        ),
        agent=course_recommender,
        context=[task_profile, task_skill_gap],
    )

    # ── Task 4: Career Strategy & Final Advice ─────────────────────────────────
    task_career_advice = Task(
        description=f"""
{context_block}
Synthesize everything — the profile, skill gaps, and learning plan — into a 
final, motivating career strategy for: {user_input}

Deliver:
1. **Recommended Career Path**: Primary path + 1 alternative pivot option
2. **6-Month Action Plan**: Concrete weekly/monthly milestones
3. **Portfolio Projects**: 2-3 specific project ideas to build while learning
4. **Job Search Strategy**: Where to apply, how to network, LinkedIn tips
5. **Salary Expectations**: Realistic entry-level and 2-year salary ranges (India + global)
6. **Red Flags to Avoid**: Common mistakes people in this situation make
7. **Motivational Note**: A personalized, genuine encouragement paragraph

This is the final output the user reads. Make it inspiring, specific, and actionable.
Use clear headers. Write like a mentor, not a robot.
""",
        expected_output=(
            "A complete career strategy document with recommended path, 6-month action plan, "
            "portfolio project ideas, job search strategy, salary expectations, red flags, "
            "and a personalized motivational note."
        ),
        agent=career_advisor,
        context=[task_profile, task_skill_gap, task_courses],
    )

    return [task_profile, task_skill_gap, task_courses, task_career_advice]
