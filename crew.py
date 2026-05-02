"""
crew.py - Crew orchestration for AI Career Counselor
Wires agents + tasks together and runs the pipeline.
"""

from crewai import Crew, Process
from agents import create_agents
from tasks import create_tasks
from memory import ConversationMemory
import os
from dotenv import load_dotenv

load_dotenv()


def run_career_counselor(user_input: str, memory: ConversationMemory) -> dict:
    """
    Run the full 4-agent career counseling pipeline.
    Returns a dict with individual agent outputs + final combined output.
    """
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY not set. Please add it to your .env file.")

    # Build agents & tasks (fresh per run so memory context is injected cleanly)
    agents = create_agents()
    memory_context = memory.get_context()
    tasks = create_tasks(agents, user_input, memory_context)

    # Assemble the crew — sequential process so each agent feeds the next
    crew = Crew(
        agents=list(agents),
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    # Kick it off
    result = crew.kickoff()

    # Extract individual task outputs
    outputs = {
        "profile":      tasks[0].output.raw if tasks[0].output else "N/A",
        "skill_gaps":   tasks[1].output.raw if tasks[1].output else "N/A",
        "courses":      tasks[2].output.raw if tasks[2].output else "N/A",
        "career_plan":  tasks[3].output.raw if tasks[3].output else "N/A",
        "full_output":  str(result),
    }

    # Store this turn in memory for follow-up queries
    memory.add(user_input=user_input, agent_output=outputs["career_plan"])

    return outputs


# ── CLI mode (for testing without Gradio) ─────────────────────────────────────
if __name__ == "__main__":
    mem = ConversationMemory()

    print("\n" + "="*60)
    print("   AI CAREER COUNSELOR  (powered by CrewAI + Groq)")
    print("="*60)
    print("Type 'quit' to exit | Type 'clear' to reset memory\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("Goodbye! Best of luck with your career 🚀")
            break
        if user_input.lower() == "clear":
            mem.clear()
            print("Memory cleared. Starting fresh!\n")
            continue

        print(f"\n[Running {4} agents... this may take 30-60 seconds]\n")
        try:
            outputs = run_career_counselor(user_input, mem)
            print("\n" + "="*60)
            print("CAREER COUNSELOR OUTPUT")
            print("="*60)
            print(outputs["full_output"])
            print(f"\n[Memory: {mem.turn_count()} turn(s) stored]\n")
        except Exception as e:
            print(f"Error: {e}\n")
