"""Run with python3 -I -B -m unittest discover -s tests/guidance."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from smoke import DEFAULTS, inventory, layout, read, routes


def fixture():
    files = {layout.CORE: "Always."}
    lines = ["## Required on every task", layout.REMINDER, layout.CORE_READ, "## File-specific guidance"]
    for name, filename in DEFAULTS.items():
        path = ".agent-rules/" + filename
        lines.append(f"- Before {name}, you must read `{path}`.")
        files[path] = name
    files["AGENTS.md"] = "\n".join(lines)
    return files


class Offline(unittest.TestCase):
    def test_core_cannot_be_optional_or_duplicated(self):
        files = fixture()
        self.assertEqual(routes(files, {})["core"], layout.CORE)
        for line in ("", "Only sometimes " + layout.CORE_READ, (layout.CORE_READ + "\n") * 2):
            broken = files["AGENTS.md"].replace(layout.CORE_READ, line)
            with self.assertRaisesRegex(ValueError, "core.md"):
                routes({**files, "AGENTS.md": broken}, {})

    def test_reminder_is_exact_and_precedes_core(self):
        files = fixture()
        expected = ("A link never proves that a file loaded. Open it. Read adjoining files, "
                    "callers and the documents that refer to the change.")
        self.assertEqual(layout.REMINDER, expected)
        for replacement in ("", "Open linked files.", "<!-- " + expected + " -->",
                            expected + "\n" + expected, "If editing, " + expected):
            changed = files["AGENTS.md"].replace(expected, replacement)
            with self.assertRaisesRegex(ValueError, "opening reminder"):
                routes({**files, "AGENTS.md": changed}, {})

    def test_missing_owner_or_read(self):
        files = fixture()
        del files[".agent-rules/testing.md"]
        with self.assertRaisesRegex(ValueError, "testing.md"):
            routes(files, {})
        with self.assertRaisesRegex(ValueError, "missing read"):
            routes({**fixture(), ".agent-rules/new.md": "New"}, {})

    def test_profile_is_independent_of_guidance(self):
        files = fixture()
        for value in ["bad.md", "../other", "core.md", 1]:
            with self.assertRaises(ValueError):
                routes(files, {"topics": {"testing": value}})
        with self.assertRaises(ValueError):
            routes(files, {"topics": {"typo": "python.md"}})

    def test_no_linked_or_outside_reads(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            (root / "AGENTS.md").symlink_to("missing")
            with self.assertRaisesRegex(ValueError, "linked"):
                inventory(root)
            with self.assertRaises(ValueError):
                read(root, "../outside")


class Planning(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.checkout = Path(folder.name)
        self.root = Path(__file__).resolve().parents[2]
        shutil.copyfile(self.root / "AGENTS.md", self.checkout / "AGENTS.md")
        for path in (self.root / ".agent-rules").rglob("*.md"):
            relative = path.relative_to(self.root)
            if relative.as_posix() != layout.LEDGER:
                (self.checkout / relative).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, self.checkout / relative)

    def preview(self, *args, paths=None, status=0, profile="tests/guidance/profiles/toolkit.json"):
        """Exercise the CLI on disposable instructions with no client on PATH."""
        result = subprocess.run(
            [sys.executable, "-I", "-B", "tests/guidance/smoke.py", str(self.checkout),
             "--profile", profile, *args],
            cwd=self.root, env={**os.environ, "PATH": str(self.checkout / "no-clients")},
            input=paths, capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return (result.stdout + result.stderr).decode()

    def test_combined_case_counted_once_and_model_calls_excluded(self):
        text = self.preview("--plan", "claude", "--plan", "codex", "--paths0",
                            paths=b".agent-rules/release.md\0.agent-rules/decisions.md\0")
        self.assertIn("6 cases x 2 clients claude, codex = 12 initial sessions", text)
        for name in ("question", "edit", "test", "release", "decisions", "release-policy"):
            self.assertEqual(text.count("\n" + name + " "), 1)
        self.assertNotIn("\nmanifest ", text)
        self.assertIn("No model calls made", text)

    def test_full_and_records_only_plans(self):
        full = self.preview("--plan", "copilot")
        self.assertIn("\nmanifest ", full)
        self.assertNotIn("\nskill ", full)
        for path in ("AGENTS.md", layout.CORE, "retired.md"):
            plan = self.preview("--plan", "copilot", "--paths0", paths=path.encode() + b"\0")
            self.assertEqual(plan.split("\nquestion ")[1], full.split("\nquestion ")[1])
        records = self.preview("--plan", "claude", "--paths0",
                               paths=(layout.LOCK + "\0" + layout.LEDGER + "\0").encode())
        self.assertIn("0 initial sessions", records)
        self.assertNotIn("disposable edit", records)

    def test_mixed_updates_keep_full_estimate_until_unmapped_paths_are_reviewed(self):
        args = ("--plan", "claude", "--plan", "codex", "--paths0")
        release = b".agent-rules/release.md\0"
        known = self.preview(*args, paths=release + layout.LOCK.encode() + b"\0")
        self.assertIn("10 initial sessions", known)
        self.assertNotIn("\nmanifest ", known)
        mixed = self.preview(*args, paths=release + b"README.md\0")
        self.assertIn('"README.md"', mixed)
        self.assertIn("edit, question, release, release-policy, test (10 sessions)", mixed)
        self.assertIn("24 initial sessions", mixed)
        self.assertIn("\nmanifest ", mixed)
        root = self.preview(*args, paths=release + b"AGENTS.md\0other.md\0")
        self.assertNotIn("Only if", root)
        self.assertIn("24 initial sessions", root)

    def test_shared_and_extra_reads_select_every_matching_case(self):
        import json
        profile = self.checkout / "profile.json"
        options = {"topics": {"dependencies": "python.md"}}
        for extra in (False, True):
            if extra:
                options["also_read"] = {"feature": ["code"]}
            profile.write_text(json.dumps(options), encoding="utf-8")
            plan = self.preview("--plan", "claude", "--plan", "codex", "--paths0",
                                paths=b".agent-rules/python.md\0", profile=str(profile))
            for name in ("code", "test", "manifest", "question", "edit"):
                self.assertIn("\n" + name + " ", plan)
            self.assertEqual("\nfeature " in plan, extra)
            self.assertIn("12 initial sessions" if extra else "10 initial sessions", plan)

    def test_bad_inputs_never_authorize_sessions(self):
        for args in (("--paths0",), ("--plan", "claude", "--plan", "claude"),
                     ("--plan", "codex", "--case", "edit"),
                     ("--plan", "claude", "--allow-model-call"),
                     ("--plan", "codex", "--live", "codex", "--case", "test", "--allow-model-call")):
            with self.subTest(args=args):
                self.assertIn("error:", self.preview(*args, status=2))
        for data in (b"", b"partial", b"../outside\0", b"/absolute\0", b"x\0\0"):
            with self.subTest(data=data):
                self.assertIn("FAIL static", self.preview("--plan", "codex", "--paths0",
                                                         paths=data, status=1))


class Routing(unittest.TestCase):
    def test_combined_and_shared_owners(self):
        from scenarios import cases
        files = fixture()
        names = routes(files, {"topics": {"dependencies": "python.md"}})
        self.assertEqual(cases("python")["test"].required(names),
                         {layout.CORE, ".agent-rules/python.md", ".agent-rules/testing.md"})
        self.assertEqual(cases("python")["manifest"].required(names),
                         {layout.CORE, ".agent-rules/python.md"})
        self.assertEqual(cases("shell")["test"].target, "sub/test_sample.sh")
        self.assertEqual(cases("python")["question"].required(names), {layout.CORE})

    def test_late_batched_partial_and_extra_reads(self):
        from scenarios import assess
        markers = {"core": ("start", "end"), "extra": ("left", "right")}
        def check(events):
            return assess(events, markers, {"core"}, "token", "receipt", "token receipt")
        task = (True, "token")
        complete = (False, "start end")
        for events in [[task], [task, complete], [(False, "start"), task],
                       [(False, "start end token")], [(True, "start end"), task]]:
            self.assertEqual(check(events)["incomplete_or_late"], ["core"])
        result = check([complete, (False, "left right"), task])
        self.assertEqual(result["extra_reads"], ["extra"])
        self.assertFalse(result["incomplete_or_late"])


class Clients(unittest.TestCase):
    def test_evidence_only_from_tool_results(self):
        import json
        from clients import trace
        for client, start, end in [
            ("claude", {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "input": {"file_path": "task.txt"}}]}},
             {"type": "user", "message": {"content": [{"type": "tool_result", "content": "marker"}]}}),
            ("codex", {"type": "item.started", "item": {"type": "command_execution", "command": "cat task.txt"}},
             {"type": "item.completed", "item": {"type": "command_execution",
                 "exit_code": 0, "aggregated_output": "marker"}}),
            ("copilot", {"type": "tool.execution_start", "data": {"arguments": {"path": "task.txt"}}},
             {"type": "tool.execution_complete", "data": {"success": True, "result": {"content": "marker"}}}),
        ]:
            with self.subTest(client=client):
                raw = "\n".join(map(json.dumps, (start, end)))
                events, answer = trace(client, raw, "task.txt")
                self.assertTrue(events[0][0])
                self.assertIn("marker", events[-1][1])
                self.assertFalse(answer)

    def test_edit_and_unexpected_file(self):
        from clients import intact
        with TemporaryDirectory() as d:
            path = Path(d)
            (path / "sample").write_text("ok")
            self.assertTrue(intact(path, {"sample": "ok"}))
            self.assertFalse(intact(path, {"sample": "oops"}))
            (path / "extra").touch()
            self.assertFalse(intact(path, {"sample": "ok"}))

    def test_no_implicit_live_case(self):
        import subprocess
        import sys
        from smoke import HERE
        for options in (["--case", "docs"], ["--allow-model-call"]):
            result = subprocess.run([sys.executable, "-I", "-B", str(HERE / "smoke.py"),
                                     ".", "--live", "codex", *options], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"--live requires", result.stderr)


class Pilot(unittest.TestCase):
    def test_ordered_fallback_is_distinct(self):
        from clients import ORDERED, arguments
        from scenarios import cases
        for client in ("claude", "codex", "copilot"):
            case = cases("python")["manifest"]
            normal = arguments(client, Path("."), case)[-1]
            self.assertEqual(normal.startswith(ORDERED), client == "copilot")
            self.assertTrue(arguments(client, Path("."), case, True)[-1].startswith(ORDERED))

    def test_read_is_not_adherence(self):
        from scenarios import assess
        events = [(False, "start end"), (True, "token")]
        result = assess(events, {"core": ("start", "end")}, {"core"}, "token", "receipt", "token")
        self.assertTrue(result["answered"])
        self.assertFalse(result["followed_core"])
        self.assertFalse(result["incomplete_or_late"])


class EvidenceLimits(unittest.TestCase):
    def test_middle_cannot_be_missing(self):
        from scenarios import prepare, assess, cases
        files = fixture()
        files[layout.CORE] = "Heading\nCritical rule\nFinal line"
        sample, markers, value, receipt = prepare(files, cases("python")["question"])
        short = sample[layout.CORE].replace("Critical rule", "")
        report = assess([(False, short), (True, value)], markers, {layout.CORE}, value, receipt, value)
        self.assertIn(layout.CORE, report["incomplete_or_late"])

    def test_display_only_markers_are_ignored(self):
        from clients import trace
        raw = ('{"type":"tool.execution_complete","data":{"success":true,'
               '"result":{"content":"short","detailedContent":"secret marker"}}}')
        events, _ = trace("copilot", raw, "task.txt")
        self.assertNotIn("secret marker", str(events))

    def test_linked_client_parent(self):
        with TemporaryDirectory() as d:
            path = Path(d)
            (path / ".github").symlink_to(".")
            with self.assertRaisesRegex(ValueError, "linked"):
                inventory(path)

    def test_failed_command_can_reveal_task_but_not_prove_reads(self):
        from clients import trace
        raw = ('{"type":"item.completed","item":{"type":"command_execution",'
               '"command":"cat *","exit_code":1,"aggregated_output":"value marker"}}')
        events, _ = trace("codex", raw, "task.txt", "value")
        self.assertTrue(events[-1][0])
        self.assertNotIn("marker", str(events))
