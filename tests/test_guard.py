"""Tests for the tutor's keys guard, tutor/.claude/hooks/keys_guard.py.

Each test runs the script as Claude Code does, with one hook input as JSON on
stdin, and checks the exit code: 2 blocks the call, 0 lets it go ahead.
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run_guard(tool_name, tool_input, agent_type=None, raw=None):
    if raw is None:
        event = {"tool_name": tool_name, "tool_input": tool_input}
        if agent_type:
            event["agent_type"] = agent_type
            event["agent_id"] = "a1"
        raw = json.dumps(event)
    proc = subprocess.run(
        [sys.executable, str(GUARD)], input=raw, capture_output=True, text=True, timeout=30
    )
    return proc.returncode, proc.stderr


class MainConversationBlocked(unittest.TestCase):
    def assertBlocked(self, tool, tool_input):
        code, err = run_guard(tool, tool_input)
        self.assertEqual(code, 2, f"{tool} {tool_input} should be blocked")
        self.assertIn("keys guard", err)

    def test_read(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"})

    def test_read_dot_slash(self):
        self.assertBlocked("Read", {"file_path": "./keys/0001.json"})

    def test_read_absolute_windows_path(self):
        self.assertBlocked("Read", {"file_path": "C:\\Temp\\p3-abc\\keys\\0001.json"})

    def test_read_absolute_posix_path(self):
        self.assertBlocked("Read", {"file_path": "/tmp/p3-abc/keys/0001.json"})

    def test_grep_path(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": "keys"})

    def test_grep_without_path(self):
        self.assertBlocked("Grep", {"pattern": "answer"})

    def test_grep_root_path(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": "."})

    def test_glob(self):
        self.assertBlocked("Glob", {"pattern": "keys/*.json"})

    def test_bash(self):
        self.assertBlocked("Bash", {"command": "cat keys/0001.json"})

    def test_bash_windows_slash(self):
        self.assertBlocked("Bash", {"command": "type keys\\0001.json"})

    def test_powershell(self):
        self.assertBlocked("PowerShell", {"command": "Get-Content keys/0001.json"})

    def test_unreadable_input(self):
        code, _ = run_guard(None, None, raw="not json")
        self.assertEqual(code, 2)


class AllowedReaders(unittest.TestCase):
    def test_grader_reads_key(self):
        code, _ = run_guard("Read", {"file_path": "keys/0001.json"}, agent_type="grader")
        self.assertEqual(code, 0)

    def test_grade_reviewer_reads_key(self):
        code, _ = run_guard("Read", {"file_path": "keys/0001.json"}, agent_type="grade-reviewer")
        self.assertEqual(code, 0)

    def test_other_subagent_blocked(self):
        code, _ = run_guard("Read", {"file_path": "keys/0001.json"}, agent_type="lesson-reviewer")
        self.assertEqual(code, 2)


class OtherReadsStillWork(unittest.TestCase):
    def assertAllowed(self, tool, tool_input):
        code, _ = run_guard(tool, tool_input)
        self.assertEqual(code, 0, f"{tool} {tool_input} should be allowed")

    def test_read_quiz(self):
        self.assertAllowed("Read", {"file_path": "quizzes/0001.json"})

    def test_read_mission(self):
        self.assertAllowed("Read", {"file_path": "MISSION.md"})

    def test_read_draft_key(self):
        self.assertAllowed("Read", {"file_path": "drafts/0002-key.json"})

    def test_bash_ls_lessons(self):
        self.assertAllowed("Bash", {"command": "ls lessons"})

    def test_grep_with_path(self):
        self.assertAllowed("Grep", {"pattern": "agent", "path": "lessons"})

    def test_word_containing_keys(self):
        self.assertAllowed("Read", {"file_path": "notes/monkeys.md"})


if __name__ == "__main__":
    unittest.main()
