import subprocess
import unittest
from unittest.mock import patch

import assistant
import Gemini_Agent_Linux as linux
import Gemini_Agent_MacOS as mac
import Gemini_Agent_Windows as windows


@patch("assistant.subprocess.run")
class ReviewTests(unittest.TestCase):
    def test_bad_responses(self, run):
        with patch("builtins.input") as ask:
            for value in ("", " ", "a\nb", "\x1b[2J", "```sh", "a\u202eb"):
                assistant.review(value, ())
            ask.assert_not_called()
        run.assert_not_called()

    def test_all_platform_policies(self, run):
        with patch("builtins.input") as ask:
            for module in (linux, mac, windows):
                for value in module.BLOCKED_COMMANDS:
                    assistant.review(value.upper(), module.BLOCKED_COMMANDS)
            ask.assert_not_called()
        run.assert_not_called()

    def test_default_is_skip(self, run):
        for value in ("", "yes", "run", "RUN "):
            with patch("builtins.input", return_value=value):
                assistant.review("echo hello", ())
        run.assert_not_called()

    @patch("builtins.input", return_value="RUN")
    def test_approved(self, ask, run):
        run.return_value = subprocess.CompletedProcess("echo hello", 0, "hello", "")
        with patch.dict("os.environ", GEMINI_API_KEY="placeholder"):
            self.assertIn("hello", assistant.review("echo hello", ()))
        run.assert_called_once()
        self.assertNotIn("GEMINI_API_KEY", run.call_args.kwargs["env"])
        self.assertEqual(run.call_args.kwargs["timeout"], 30)

    @patch("builtins.input", return_value="RUN")
    def test_timeout(self, ask, run):
        run.side_effect = subprocess.TimeoutExpired("echo hello", 30)
        self.assertIn("timed out", assistant.review("echo hello", ()))
