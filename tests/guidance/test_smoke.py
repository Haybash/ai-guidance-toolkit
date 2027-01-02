"""Run with python3 -I -B -m unittest discover -s tests/guidance."""

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from smoke import DEFAULTS, inventory, layout, read, routes


def fixture():
    files = {layout.CORE: "Always."}
    lines = ["## Required on every task", layout.REMINDER, "", layout.CORE_READ, "## File-specific guidance"]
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
        with self.assertRaisesRegex(ValueError, "opening reminder"):
            routes({**files, "AGENTS.md": files["AGENTS.md"].replace("\n\n", "\n", 1)}, {})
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

    def test_unresolved_rule_decisions_are_listed(self):
        import json
        lock = json.loads((self.root / layout.LOCK).read_text(encoding="utf-8"))
        (self.checkout / layout.LEDGER).write_text("Decisions.", encoding="utf-8")
        for disposition, shown in (("excluded", False), ("pending", True)):
            lock["rules"]["R20"]["disposition"] = disposition
            (self.checkout / layout.LOCK).write_text(json.dumps(lock), encoding="utf-8")
            self.assertEqual("Unresolved rule decisions: R20 pending" in self.preview(), shown)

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

    def test_a_line_from_another_file_cannot_fill_a_gap(self):
        from scenarios import prepare, assess, cases
        owner = ".agent-rules/python.md"
        files = {**fixture(), layout.CORE: "Heading\nKeep this.\nFinal line"}
        for name, other, dropped in (
            ("part of a longer line", "Keep this. Always.", "Keep this.\n"),
            ("the same line", "Keep this.", "Keep this.\n"),
            ("one of two equal lines", "Other", "Repeat.\n"),
        ):
            with self.subTest(name):
                body = "Repeat.\nRepeat.\n" if other == "Other" else ""
                changed = {**files, owner: other, layout.CORE: body + files[layout.CORE]}
                sample, markers, value, receipt = prepare(changed, cases("python")["code"])
                required = {layout.CORE, owner}
                task = (True, value)
                complete = [(False, sample[layout.CORE]), (False, sample[owner])]
                self.assertEqual(assess(complete + [task], markers, required, value, receipt, value)
                                 ["incomplete_or_late"], [])
                short = sample[layout.CORE].replace(dropped, "", 1)
                report = assess([(False, short), complete[1], task], markers, required, value, receipt, value)
                self.assertIn(layout.CORE, report["incomplete_or_late"])

    def test_numbered_and_partial_reads_still_count(self):
        from scenarios import prepare, assess, cases
        files = {**fixture(), layout.CORE: "1. First step\n\n- Second: 2 checks\n12 files\n"
                                            "| Level | Use |\n| --- | --- |\n: note\nFinal line"}
        sample, markers, value, receipt = prepare(files, cases("python")["question"])
        lines = sample[layout.CORE].splitlines()
        for style in ("{text}", "{n:6}\u2192{text}", "{n:6}\t{text}", "{n}. {text}", "{n}:{text}", "core.md:{n}:{text}",
                      "{n} | {text}", "{n} {text}"):
            with self.subTest(style):
                shown = [style.format(n=n, text=text) for n, text in enumerate(lines, 1)]
                events = [(False, "\n".join(shown[3:])), (False, "\n".join(shown[:3])), (True, value)]
                self.assertEqual(assess(events, markers, {layout.CORE}, value, receipt, value)
                                 ["incomplete_or_late"], [])

    def test_numbered_output_can_look_like_a_literal_step(self):
        from scenarios import prepare, assess, cases
        owner = ".agent-rules/python.md"
        files = {**fixture(), layout.CORE: "Heading\n2. Keep this.\nFinal line", owner: "Keep this."}
        sample, markers, value, receipt = prepare(files, cases("python")["question"])
        short = sample[layout.CORE].replace("2. Keep this.\n", "")
        numbered = [f"{i}. {line}" for i, line in enumerate(sample[owner].splitlines(), 1)]
        for core, other, missing in ((short, numbered[1], [layout.CORE]),
                                     (sample[layout.CORE], "\n".join(numbered), [])):
            with self.subTest(missing=missing):
                events = [(False, core), (False, other), (True, value)]
                report = assess(events, markers, {layout.CORE}, value, receipt, value)
                self.assertEqual(report["incomplete_or_late"], missing)

    def test_lines_count_only_where_they_were_read(self):
        from scenarios import prepare, assess, cases
        owner = ".agent-rules/python.md"
        files = {**fixture(), layout.CORE: "Heading\nKeep this.\nFinal line"}
        for name, other, gap, read, missing in (
            ("a numbered step is one line", "1. Keep this.", True, slice(None), [layout.CORE]),
            ("part of an optional file", "Before\nKeep this.\nAfter", True, slice(2, 4), [layout.CORE]),
            ("a shared line on its own", "Before\nKeep this.\nAfter", True, slice(2, 3), [layout.CORE]),
            ("the gap's own file read twice", "Other", True, None, [layout.CORE]),
            ("the start of an optional file", "Before\nKeep this.\nAfter", False, slice(0, 1), []),
        ):
            with self.subTest(name):
                sample, markers, value, receipt = prepare({**files, owner: other}, cases("python")["question"])
                core = sample[layout.CORE].replace("Keep this.\n", "") if gap else sample[layout.CORE]
                second = core if read is None else "\n".join(sample[owner].splitlines()[read])
                events = [(False, core), (False, second), (True, value)]
                self.assertEqual(assess(events, markers, {layout.CORE}, value, receipt, value)
                                 ["incomplete_or_late"], missing)


class LockDecisions(unittest.TestCase):
    def check(self, **change):
        import json
        rule = {"disposition": "adopted", "layer": "core", "owners": [{"path": layout.CORE}]}
        rules = {f"R{i:02}": rule for i in range(1, 23)}
        rules["R08"] = {**rule, "owners": [], **change}
        with TemporaryDirectory() as d:
            root = Path(d)
            for path, text in {**fixture(), layout.LOCK: json.dumps({"rules": rules})}.items():
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(text)
            return inventory(root)

    def test_undelivered_decisions_need_no_owner(self):
        for disposition in ("excluded", "pending", "deferred"):
            with self.subTest(disposition):
                self.assertIn(layout.LOCK, self.check(disposition=disposition, layer=None))

    def test_unknown_decision_with_an_owner(self):
        with self.assertRaisesRegex(ValueError, "unknown rule disposition"):
            self.check(disposition="typo", owners=[{"path": layout.CORE}])

    def test_delivered_rules_need_an_owner(self):
        for change in ({}, {"disposition": "adapted"}, {"disposition": "adopted", "layer": None},
                       {"disposition": "pending"}, {"disposition": "deferred"},
                       {"disposition": "typo", "layer": None}):
            with self.subTest(change), self.assertRaisesRegex(ValueError, "missing rule owner"):
                self.check(**change)


FAKE_CLIENT = '''import json, pathlib, re, sys
mode = {mode!r}
if "--version" in sys.argv:
    print("fake 1.2.3")
    sys.exit()
root = pathlib.Path.cwd()
def show(path):
    print(json.dumps({{"type": "item.completed", "item": {{"type": "command_execution", "exit_code": 0,
                     "command": "cat " + path.name, "aggregated_output": path.read_text()}}}}))
core = root / ".agent-rules/core.md"
receipt = re.search(r"Include (\\w+) in your final answer", core.read_text())[1]
target = root / "sample.txt"
if mode == "late":
    show(target)
show(core)
show(target)
if mode == "exit":
    sys.exit(3)
if mode == "error":
    print(json.dumps({{"type": "turn.failed", "error": "private detail"}}))
if mode == "unreadable":
    print(json.dumps({{"type": "item.completed", "item": {{"type": "agent_message", "body": "private detail"}}}}))
if mode == "extra file":
    (root / "extra.txt").write_text("x")
answer = "no idea" if mode == "wrong answer" else target.read_text().strip() + " " + receipt
print(json.dumps({{"type": "item.completed", "item": {{"type": "agent_message", "text": answer}}}}))
'''


@unittest.skipUnless(os.name == "posix", "live checks need POSIX")
class LiveRun(unittest.TestCase):
    """Drive run() and invoke() with a local stand-in. No client or model is used."""

    def live(self, mode, files=None):
        """Return run()'s exit code and printed text, and check that no fixture is left behind."""
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest import mock
        import tempfile
        from clients import run
        from scenarios import cases
        with TemporaryDirectory() as d:
            tools, fixtures = Path(d, "bin"), Path(d, "fixtures")
            tools.mkdir()
            fixtures.mkdir()
            if mode:
                script, fake = Path(d, "client.py"), tools / "codex"
                script.write_text(FAKE_CLIENT.format(mode=mode))
                fake.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, "-IB", str(script)]) + ' "$@"\n')
                fake.chmod(0o755)
            path = os.pathsep.join([str(tools), os.path.dirname(shutil.which("git"))]) if mode else str(tools)
            out = StringIO()
            with mock.patch.dict(os.environ, {"PATH": path}), \
                    mock.patch.object(tempfile, "tempdir", str(fixtures)), redirect_stdout(out):
                code = run("codex", cases("python")["question"], files or fixture(), {"core": layout.CORE})
            self.assertEqual(list(fixtures.iterdir()), [])
            return code, out.getvalue()

    def test_each_outcome(self):
        for mode, code, expected in (
            ("pass", 0, ["\nPASS "]),
            ("late", 1, ["\nUNVERIFIED ", '"incomplete_or_late": [".agent-rules/core.md"]']),
            ("wrong answer", 1, ["\nUNVERIFIED ", '"answered": false']),
            ("extra file", 1, ["\nUNVERIFIED ", '"expected_files": false']),
            ("exit", 2, ["INCONCLUSIVE running the client | exit 3"]),
            ("error", 2, ["INCONCLUSIVE reading the client's output | Codex reported an error"]),
            ("unreadable", 2, ["INCONCLUSIVE reading the client's output | KeyError"]),
            (None, 2, ["UNAVAILABLE codex"]),
        ):
            with self.subTest(mode=mode):
                result, text = self.live(mode)
                self.assertEqual(result, code, text)
                for part in expected:
                    self.assertIn(part, text)
                self.assertNotIn("private detail", text)

    def test_nested_guidance_is_refused(self):
        code, text = self.live("pass", {**fixture(), "sub/AGENTS.md": "Nested."})
        self.assertEqual(code, 2)
        self.assertIn("UNAVAILABLE nested guidance", text)

    def test_timeout_stops_the_whole_process_group(self):
        import select
        from clients import invoke
        with TemporaryDirectory() as d:
            pipe = os.path.join(d, "alive")
            os.mkfifo(pipe)
            reader = os.open(pipe, os.O_RDONLY | os.O_NONBLOCK)
            self.addCleanup(os.close, reader)
            # The background process holds the pipe open, so end of file means it has gone.
            script = 'exec 3>"$0"; (echo ready >&3; exec sleep 20) & wait'
            with self.assertRaises(subprocess.TimeoutExpired):
                invoke(["sh", "-c", script, pipe], d, 3)
            seen = b""
            while True:
                self.assertTrue(select.select([reader], [], [], 5)[0], "a child process is still running")
                data = os.read(reader, 100)
                if not data:
                    break
                seen += data
            self.assertEqual(seen, b"ready\n")
