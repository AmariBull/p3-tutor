"""PreToolUse guard: keep keys/ away from the tutor's main conversation.

Claude Code runs this before every Read, Grep, Glob, Bash and PowerShell call
(see tutor/.claude/settings.json) and sends the call as JSON on stdin.
A call that reaches keys/ is blocked (exit 2, message on stderr) unless it comes
from a subagent allowed to read answer keys; every other call goes ahead (exit 0).
Input that cannot be read is blocked, so a broken call never slips through.
"""

import json
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}

# "keys" as a path segment: keys/..., ./keys, C:\ws\keys\0001.json, "keys" alone.
KEYS_SEGMENT = re.compile(r"(?:^|[\s/\\\"'=:(,;|&<>`])keys(?:[/\\*\s\"'),;|&<>`]|$)", re.IGNORECASE)

BLOCK_MESSAGE = (
    "Blocked by the tutor's keys guard: answer keys in keys/ are not readable from the "
    "main conversation, so quiz answers stay with the learner. To grade, start the "
    "grader subagent; to tutor, work from quizzes/, lessons/ and the learner files."
)
GREP_MESSAGE = (
    "Blocked by the tutor's keys guard: a search with no path would read the answer keys "
    "in keys/. Give Grep a path, such as quizzes/, lessons/ or learning-records/."
)


def touches_keys(value):
    """True when any string in value names keys/ as a path segment."""
    if isinstance(value, str):
        return bool(KEYS_SEGMENT.search(value))
    if isinstance(value, dict):
        return any(touches_keys(v) for v in value.values())
    if isinstance(value, list):
        return any(touches_keys(v) for v in value)
    return False


def decide(event):
    """Return (exit_code, message) for one hook event."""
    if not isinstance(event, dict):
        return 2, BLOCK_MESSAGE
    if event.get("agent_type") in ALLOWED_AGENTS:
        return 0, ""
    tool = event.get("tool_name", "")
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return 2, BLOCK_MESSAGE
    if touches_keys(tool_input):
        return 2, BLOCK_MESSAGE
    # A Grep with no path searches the whole workspace, keys/ included.
    if tool == "Grep" and not str(tool_input.get("path") or "").strip(" ./\\"):
        return 2, GREP_MESSAGE
    return 0, ""


def main():
    try:
        event = json.loads(sys.stdin.read() or "null")
    except (ValueError, UnicodeDecodeError):
        event = None
    code, message = decide(event)
    if code:
        sys.stderr.write(message + "\n")
    sys.exit(code)


if __name__ == "__main__":
    main()
