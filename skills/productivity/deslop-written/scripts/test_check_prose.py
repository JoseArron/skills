#!/usr/bin/env python3
"""Unit tests for check_prose.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SCRIPT_PATH = SCRIPT_DIR / "check_prose.py"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import check_prose  # noqa: E402


class TestCheckProseRules(unittest.TestCase):
    def test_clean_prose_passes(self) -> None:
        text = (
            "# Release notes\n\n"
            "Batching database writes cut p95 latency from 840 ms to 190 ms.\n\n"
            "The migration drops two unused indexes on the invoices table. "
            "Operators can run it online without locking reads.\n\n"
            "Use `--json` for machine output or see https://example.com/a--b!delve.\n"
        )
        result = check_prose.check_text(text, path="clean.md")
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["stats"]["prose_paragraphs"], 3)

    def test_em_dash_and_spaced_double_hyphen_exact_line_col(self) -> None:
        text = (
            "Line one is plain.\n"
            "The retry loop \u2014 built in June \u2014 exits early.\n"
            "The policy -- which affected 12 teams -- ended in May.\n"
            "Flags like --stdin and --json stay valid.\n"
            "---\n"
            "| col | val |\n"
            "| --- | -- |\n"
        )
        result = check_prose.check_text(text, path="dash.md")
        errors = result["errors"]
        self.assertEqual(len(errors), 4)
        self.assertEqual(
            [(e["line"], e["col"], e["rule"]) for e in errors],
            [
                (2, 16, "em_dash"),
                (2, 32, "em_dash"),
                (3, 12, "em_dash"),
                (3, 39, "em_dash"),
            ],
        )

    def test_exclamation_marks_and_markdown_exceptions(self) -> None:
        text = (
            "Shipped on Tuesday!\n"
            "![Architecture diagram](diagram.png)\n"
            "<!-- internal comment! -->\n"
            "> [!NOTE]\n"
            "> Keep the lock file.\n"
            "Check `x != y` and \"Watch out!\" before merging.\n"
        )
        result = check_prose.check_text(text, path="bang.md")
        errors = result["errors"]
        self.assertEqual(len(errors), 1)
        self.assertEqual((errors[0]["line"], errors[0]["col"], errors[0]["rule"]), (1, 19, "exclamation"))

    def test_curated_cliches_detected(self) -> None:
        samples = [
            "We delve into the parser.",
            "This tapestry of services scales.",
            "The uptime is a testament to testing.",
            "Reliability is paramount here.",
            "Take a holistic view of telemetry.",
            "Teams leverage the shared cache.",
            "We leveraged the existing queue.",
            "Services utilize HTTP/2.",
            "The plugin integrates seamlessly.",
            "A robust retry policy handles timeouts.",
            "Read the comprehensive specification.",
            "Caching had a transformative effect.",
            "This release plays a pivotal role.",
            "In the realm of distributed storage.",
            "The error message gives a nuanced view.",
            "It's worth noting that retries stop at five.",
            "It is important to note the memory cap.",
            "In conclusion, drop the old table.",
            "In today's deployments, TLS is mandatory.",
            "At its core, the queue is an append-only log.",
            "Moreover, latency fell by 40 ms.",
            "Furthermore, disk usage dropped.",
            "Additionally, we removed two flags.",
            "Let us dive into the query plan.",
            "Zero-copy I/O is a game-changer.",
            "Indexes unlock faster lookups.",
            "Strict types elevate code quality.",
            "Shared templates foster consistency.",
        ]
        for sentence in samples:
            with self.subTest(sentence=sentence):
                res = check_prose.check_text(sentence, path="cliche.md")
                cliche_errors = [e for e in res["errors"] if e["rule"] == "cliche"]
                self.assertGreaterEqual(len(cliche_errors), 1, f"Expected cliche flag for: {sentence}")

    def test_leverage_noun_not_flagged(self) -> None:
        text = (
            "Financial leverage rises when debt outpaces revenue.\n\n"
            "Vendors have leverage over single-source buyers.\n\n"
            "The leverage ratio stayed below 2.1 in Q4.\n"
        )
        res = check_prose.check_text(text, path="noun.md")
        self.assertEqual(res["errors"], [])

    def test_contrast_parallelism_detected(self) -> None:
        text = (
            "The cache is not just fast, but reliable.\n"
            "It's not a styling bug, it's a state bug.\n"
            "This pass is not about style, it's about clarity.\n"
        )
        res = check_prose.check_text(text, path="contrast.md")
        errors = res["errors"]
        self.assertEqual(len(errors), 3)
        self.assertEqual([e["rule"] for e in errors], ["contrast_parallelism"] * 3)
        self.assertEqual([(e["line"], e["col"]) for e in errors], [(1, 14), (2, 1), (3, 14)])

    def test_repeated_paragraph_opener(self) -> None:
        text = (
            "The worker polls the queue every second.\n\n"
            "The scheduler assigns jobs by tenant.\n\n"
            "The dashboard reads metrics from Postgres.\n"
        )
        res = check_prose.check_text(text, path="opener.md")
        errors = [e for e in res["errors"] if e["rule"] == "repeated_opener"]
        self.assertEqual(len(errors), 1)
        self.assertEqual((errors[0]["line"], errors[0]["col"]), (5, 1))
        self.assertIn("3 consecutive paragraphs", errors[0]["message"])

    def test_repeated_opener_resets_across_heading(self) -> None:
        text = (
            "The worker polls the queue every second.\n\n"
            "The scheduler assigns jobs by tenant.\n\n"
            "## Next section\n\n"
            "The dashboard reads metrics from Postgres.\n"
        )
        res = check_prose.check_text(text, path="heading_reset.md")
        self.assertEqual(res["errors"], [])

    def test_uniform_rhythm_warning_does_not_fail_as_error(self) -> None:
        para_a = " ".join(["alpha"] * 38) + "."
        para_b = " ".join(["bravo"] * 40) + "."
        para_c = " ".join(["charlie"] * 39) + "."
        para_d = " ".join(["delta"] * 41) + "."
        text = "\n\n".join([para_a, para_b, para_c, para_d]) + "\n"

        res = check_prose.check_text(text, path="uniform.md")
        self.assertEqual(res["errors"], [])
        self.assertEqual(len(res["warnings"]), 1)
        self.assertEqual(res["warnings"][0]["rule"], "uniform_paragraph_length")
        self.assertEqual(res["warnings"][0]["line"], 1)

    def test_varied_rhythm_and_short_paragraphs_do_not_warn(self) -> None:
        varied = "\n\n".join(
            [
                " ".join(["alpha"] * 12) + ".",
                " ".join(["bravo"] * 45) + ".",
                " ".join(["charlie"] * 80) + ".",
                " ".join(["delta"] * 34) + ".",
                " ".join(["echo"] * 65) + ".",
            ]
        )
        res_varied = check_prose.check_text(varied, path="varied.md")
        self.assertEqual(res_varied["warnings"], [])

        short_uniform = "\n\n".join(
            [
                " ".join(["alpha"] * 20) + ".",
                " ".join(["bravo"] * 20) + ".",
                " ".join(["charlie"] * 20) + ".",
                " ".join(["delta"] * 20) + ".",
            ]
        )
        res_short = check_prose.check_text(short_uniform, path="short.md")
        self.assertEqual(res_short["warnings"], [])

    def test_ignores_code_blocks_inline_code_urls_and_quotes(self) -> None:
        text = (
            "```markdown\n"
            "In conclusion, delve into this robust tapestry — a game-changer!\n"
            "It's not just fast, but pivotal.\n"
            "```\n\n"
            "~~~text\n"
            "Moreover -- utilize holistic leverage!\n"
            "~~~\n\n"
            "Inline code like `delve — robust!` and ``paramount -- unlock!`` stays ignored.\n\n"
            "See [the spec](https://example.com/delve--robust!pivotal) and "
            "https://example.com/utilize—seamlessly!\n\n"
            'The customer wrote "In today\'s realm, delve into our robust tapestry — wow!" '
            "and \u201cMoreover, it's not about speed, it's about trust!\u201d in the ticket.\n"
        )
        res = check_prose.check_text(text, path="masked.md")
        self.assertEqual(res["errors"], [])


class TestCheckProseCLI(unittest.TestCase):
    def _run_cli(self, args: list[str], stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH), *args],
            input=stdin_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=False,
        )

    def test_cli_file_clean_exits_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "clean.md"
            path.write_text("The script checks files and prints line numbers.\n", encoding="utf-8")
            proc = self._run_cli([str(path)])
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("0 errors, 0 warnings", proc.stdout)

    def test_cli_file_sloppy_exits_one_with_line_col(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "sloppy.md"
            path.write_text(
                "Intro line.\nWe delve into the cache \u2014 fast!\n",
                encoding="utf-8",
            )
            proc = self._run_cli([str(path)])
            self.assertEqual(proc.returncode, 1)
            self.assertIn(f"{path}:2:4: [error] cliche", proc.stdout)
            self.assertIn(f"{path}:2:25: [error] em_dash", proc.stdout)
            self.assertIn(f"{path}:2:31: [error] exclamation", proc.stdout)

    def test_cli_stdin_json(self) -> None:
        proc = self._run_cli(
            ["--stdin", "--json"],
            stdin_text="Moreover, the retry loop \u2014 built in May \u2014 runs hourly.\n",
        )
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["total_errors"], 3)
        self.assertEqual(payload["total_warnings"], 0)
        self.assertEqual(payload["files"][0]["path"], "<stdin>")
        rules = [e["rule"] for e in payload["files"][0]["errors"]]
        self.assertEqual(rules, ["cliche", "em_dash", "em_dash"])

    def test_cli_warnings_only_exits_zero(self) -> None:
        text = "\n\n".join(
            [
                " ".join(["one"] * 36) + ".",
                " ".join(["two"] * 37) + ".",
                " ".join(["three"] * 36) + ".",
                " ".join(["four"] * 38) + ".",
            ]
        )
        proc = self._run_cli(["--stdin", "--json"], stdin_text=text)
        self.assertEqual(proc.returncode, 0, proc.stdout)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["total_errors"], 0)
        self.assertEqual(payload["total_warnings"], 1)


if __name__ == "__main__":
    unittest.main()
