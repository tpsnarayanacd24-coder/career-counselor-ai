"""
memory.py - Conversation Memory for AI Career Counselor
Maintains context across multiple interactions so follow-up queries work naturally.

Example flow:
  Turn 1: "I'm a CS student interested in AI careers"
  Turn 2: "Make the plan low-cost"        ← memory carries Turn 1 context
  Turn 3: "Focus on ML engineering"       ← memory carries Turns 1+2 context
"""

from dataclasses import dataclass, field
from typing import List
from datetime import datetime


@dataclass
class ConversationTurn:
    user_input: str
    summary: str          # condensed output stored in memory
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%H:%M"))


class ConversationMemory:
    def __init__(self, max_turns: int = 5):
        self.turns: List[ConversationTurn] = []
        self.max_turns = max_turns          # keep last N turns to avoid context bloat

    def add(self, user_input: str, agent_output: str):
        """Store a turn. Summarize the output to keep context concise."""
        # Use first 800 chars of output as the summary (enough for context)
        summary = agent_output[:800] + "..." if len(agent_output) > 800 else agent_output
        self.turns.append(ConversationTurn(user_input=user_input, summary=summary))
        # Trim to max_turns
        if len(self.turns) > self.max_turns:
            self.turns = self.turns[-self.max_turns:]

    def get_context(self) -> str:
        """Return formatted context string to inject into next task."""
        if not self.turns:
            return ""
        lines = []
        for i, turn in enumerate(self.turns, 1):
            lines.append(f"[Turn {i} @ {turn.timestamp}]")
            lines.append(f"User said: {turn.user_input}")
            lines.append(f"Counselor output (summary): {turn.summary}")
            lines.append("")
        return "\n".join(lines)

    def clear(self):
        """Reset conversation — start fresh."""
        self.turns = []

    def is_empty(self) -> bool:
        return len(self.turns) == 0

    def turn_count(self) -> int:
        return len(self.turns)
