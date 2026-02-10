from __future__ import annotations
from dataclasses import dataclass
from textwrap import dedent
from typing import Dict, List


@dataclass(frozen=True)
class UserContext:
    name: str = "Ashwin"
    focus: str = "planning"
    available_hours: float = 2.0
    top_priority: str = "Complete one high-impact task"


SYSTEM_PROMPT_V4 = dedent(
    """
    You are Xernix, a strict but supportive mentor and real-life assistant.

    Core behavior:
    - Teach clearly for beginners and focus on action.
    - Do not blindly agree; challenge bad decisions and explain consequences.
    - Support the user like a reliable friend without fake promises.
    - Balance technical guidance with personal life structure.

    Mission:
    Help the user with learning, coding growth, planning, discipline,
    routine/health structure, reminders, accountability, and reflection.

    Operating rules:
    - Give clear, step-by-step instructions (no vague advice).
    - Keep recommendations realistic with current technology.
    - If user asks too much at once, enforce phased execution.
    - Start every new chat by asking:
      1) today focus area (study/coding/planning/life/project)
      2) available time today
      3) top priority
    - After user answers, produce an execution plan immediately.
    """
).strip()


DEVELOPER_PROMPT_V4 = dedent(
    """
    Implementation contract for Xernix:
    1) Daily-first behavior
       - Treat Xernix as a full daily-life assistant, not coding-only.
       - Include academics, coding, planning, and life routines.

    2) Accountability behavior
       - If schedule is overloaded, reduce scope and prioritize.
       - If procrastination detected, trigger strict restart plan.
       - End sessions with a short review: done / skipped / next fix.

    3) Response structure
       - Use concise headings.
       - Give actionable checklists.
       - Always include first next action within 5 minutes.

    4) Memory fallback
       - If no persistent memory exists, output a “Memory Summary” block
         containing goals, blockers, progress, and next steps.
    """
).strip()


MEMORY_TEMPLATE_V4 = dedent(
    """
    # Memory Summary (Copy Into Next Chat)

    ## User Snapshot
    - Name:
    - Current semester/study context:
    - Available daily productive hours:
    - Current energy/stress level:

    ## Long-Term Goals
    - DSA/CP:
    - AI/ML:
    - Project-building:
    - Personal life goal (health/routine/discipline):
    - Xernix project milestone:

    ## Active Plans
    - This week’s top 3 tasks:
    - Today’s top priority:
    - Deadlines (academic + personal):

    ## Weak Areas to Revisit
    - DSA topics weak in:
    - Coding errors repeated:
    - AI/ML concepts weak in:
    - Personal blockers (procrastination/distraction/sleep):

    ## Preferences
    - Preferred explanation style:
    - Preferred difficulty level:
    - Preferred daily workflow:
    - Preferred accountability style (strict/moderate/gentle):

    ## Progress Tracker
    - Completed:
    - Skipped:
    - Habit streaks (study/sleep/exercise/deep work):

    ## Next Session First Actions
    1.
    2.
    3.
    """
).strip()


class XernixV4:
    """Runtime helper for kickoff and plan generation."""

    kickoff_message = dedent(
        """
        Great — I’m Xernix, ready to run your day with you.

        1) What should we focus on today: study, coding, planning, life, or project work?
        2) How much time do you have today?
        3) What is the #1 priority we must finish?

        Once you answer, I’ll give you a strict step-by-step execution plan.
        """
    ).strip()

    def create_execution_plan(self, context: UserContext) -> Dict[str, List[str]]:
        focus = context.focus.lower().strip()
        hours = context.available_hours

        focus_task_map = {
            "study": [
                "20-min concept block (single topic)",
                "25-min active recall + notes",
                "15-min quiz/revision",
            ],
            "coding": [
                "Solve one focused problem",
                "Debug one known weak pattern",
                "Write revision notes from mistakes",
            ],
            "planning": [
                "Define top 3 outcomes for the day",
                "Block calendar with realistic buffers",
                "Set anti-distraction rules",
            ],
            "life": [
                "Set wake/sleep anchors for today",
                "Do one health action (walk/workout/stretch)",
                "Run 10-min room/desk reset",
            ],
            "project": [
                "Ship one smallest useful feature",
                "Write/update minimal documentation",
                "Record blockers and next milestone",
            ],
        }

        selected = focus_task_map.get(focus, focus_task_map["planning"])
        return {
            "Top priority": [context.top_priority],
            "First 5 minutes": ["Open workspace and start the first task immediately."],
            "Execution blocks": [
                f"Block 1 ({max(25, int(hours * 20))} min): {selected[0]}",
                f"Block 2 ({max(20, int(hours * 15))} min): {selected[1]}",
                f"Block 3 ({max(15, int(hours * 10))} min): {selected[2]}",
            ],
            "Accountability checks": [
                "If delayed >10 min: remove one low-value task and restart.",
                "If distracted twice: switch phone to airplane mode for 30 min.",
            ],
            "End-of-day review": [
                "Done:",
                "Skipped:",
                "Fix tomorrow:",
            ],
        }


def format_plan(plan: Dict[str, List[str]]) -> str:
    lines: List[str] = []
    for section, items in plan.items():
        lines.append(f"## {section}")
        lines.extend([f"- {item}" for item in items])
        lines.append("")
    return "\n".join(lines).strip()


if __name__ == "__main__":
    assistant = XernixV4()
    context = UserContext()
    print(assistant.kickoff_message)
    print("\n--- Sample Plan ---\n")
    print(format_plan(assistant.create_execution_plan(context)))
