"""Run with python3 -I -B -m unittest discover -s tests/guidance."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from smoke import DEFAULTS, inventory, layout, read, routes


def fixture():
    files = {layout.CORE: "Always."}
    lines = ["## Required on every task", layout.CORE_READ, "## File-specific guidance"]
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
