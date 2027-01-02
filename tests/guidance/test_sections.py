"""Mutations of an untracked root should fail even when every link still works."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from smoke import HERE, inventory, layout, routes
from scenarios import SKILL_GUIDES, assess, cases, prepare
from test_smoke import fixture


def local_fixture():
    files = fixture()
    files["AGENTS.md"] += """
- **Release** — Before reviewing or tagging, you must read `.agent-rules/release.md`.
- **History** — Before revisiting decisions, you must read [prior decisions](.agent-rules/decisions.md).
## Approval
Only push when asked
in this conversation.
"""
    files[".agent-rules/release.md"] = "Run the release script."
    files[".agent-rules/decisions.md"] = "Retain declined proposals."
    return files, {
        "topics": {"release": "release.md", "decisions": "decisions.md"},
        "sections": {"Approval": ["Only push when asked in this conversation."]},
        "absent_headings": ["To do", "Old decisions"],
        "triggers": {"release": ["reviewing", "tagging"], "decisions": ["revisiting"]},
        "scoped": {"release": ["Run the release script."], "decisions": ["declined proposals"]},
    }


class Sections(unittest.TestCase):
    def test_active_scope_and_removal(self):
        files, profile = local_fixture()
        root = files["AGENTS.md"]
        routes(files, profile)
        for title in ("## To do", "## Old decisions"):
            routes({**files, "AGENTS.md": root + "\n```\n" + title + "\n```"}, profile)
            with self.assertRaisesRegex(ValueError, "unexpected root"):
                routes({**files, "AGENTS.md": root + "\n" + title}, profile)

    def test_safeguard_must_remain_in_the_right_place(self):
        files, profile = local_fixture()
        first, rule = files["AGENTS.md"].split("Only push")
        rule = "Only push" + rule
        for changed in ("", rule.split("in this")[0], "<!--" + rule + "-->",
                        "```\n" + rule + "```", "## Other\n" + rule, "## Approval\n" + rule):
            with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "root"):
                routes({**files, "AGENTS.md": first + changed}, profile)

    def test_trigger_must_be_on_its_own_active_read(self):
        files, profile = local_fixture()
        root = files["AGENTS.md"]
        for changed in ("tagging", "tagging <!-- reviewing -->", "tagging\n- reviewing"):
            broken = root.replace("reviewing or tagging", changed)
            with self.assertRaisesRegex(ValueError, "trigger"):
                routes({**files, "AGENTS.md": broken}, profile)

    def test_no_copied_or_missing_procedures(self):
        files, profile = local_fixture()
        owner = ".agent-rules/release.md"
        for path in ("AGENTS.md", layout.CORE, owner):
            text = "A link only." if path == owner else files[path] + "\n" + files[owner]
            with self.assertRaisesRegex(ValueError, "scoped detail"):
                routes({**files, path: text}, profile)

    def test_missing_profile_owner_and_invalid_expectations(self):
        files, profile = local_fixture()
        for change in ({"topics": {"release": "other.md"}}, {"sections": {"Approval": []}},
                       {"triggers": []}, {"absent_headings": "To do"}, {"scoped": {"release": [""]}}):
            with self.assertRaises(ValueError):
                routes(files, {**profile, **change})

    def test_combined_task_needs_both_before_work(self):
        files, profile = local_fixture()
        paths = routes(files, profile)
        case = cases("python")["release-policy"]
        sample, markers, value, receipt = prepare(files, case)
        required = case.required(paths)
        self.assertEqual(required, {layout.CORE, paths["release"], paths["decisions"]})
        self.assertEqual(cases("python")["question"].required(paths), {layout.CORE})
        for omitted in required:
            events = [(False, sample[p]) for p in required - {omitted}]
            events.extend([(True, value), (False, sample[omitted])])
            result = assess(events, markers, required, value, receipt, value + receipt)
            self.assertEqual(result["incomplete_or_late"], [omitted])

    def test_local_cases_are_opt_in(self):
        paths = routes(fixture(), {})
        self.assertFalse(set(cases("python")["release"].topics) <= paths.keys())
        self.assertNotIn("decisions", paths)

    def test_profiles_cover_local_cases(self):
        expected = {"toolkit": ["release", "decisions", "release-policy"],
                    "agent-dev-workflow": ["contracts", "navigation"],
                    "utility-skills": ["validation", "skill", "navigation", "release"],
                    "trailhead": ["screenshots", "navigation"], "refactoring": ["refactor"]}
        for name, names in expected.items():
            profile = json.loads((HERE / "profiles" / (name + ".json")).read_text())
            language = profile.get("language", "python")
            available = profile["topics"].keys() | {"testing", "docs", "code", "guidance"}
            if profile.get("sample_skills"):
                available.update(SKILL_GUIDES)
            for key in names:
                case = cases(language, profile.get("also_read"))[key]
                self.assertFalse(case.edit)
                self.assertTrue(set(case.topics) <= available)
                self.assertIn("token", case.body.format(value="token"))

    def test_toolkit_routes_require_the_trigger_even_without_a_lock(self):
        profile = json.loads((HERE / "profiles/toolkit.json").read_text())
        root = HERE.parents[1]
        files = {"AGENTS.md": (root / "AGENTS.md").read_text(encoding="utf-8")}
        for path in (root / ".agent-rules").rglob("*.md"):
            key = path.relative_to(root).as_posix()
            if key != layout.LEDGER:
                files[key] = path.read_text(encoding="utf-8")
        paths = routes(files, profile)
        for topic, name, phrase in (
            ("code", "code", "public contracts"),
            ("dependencies", "manifest", "manifests"),
            ("testing", "test", "expected outputs"),
            ("docs", "docs", "reference documents"),
            ("guidance", "guidance", "project memory"),
            ("layout", "layout", "placing files"),
            ("features", "feature", "before choosing files"),
        ):
            with self.subTest(topic=topic):
                self.assertIn(paths[topic], cases("python")[name].required(paths))
                changed = files["AGENTS.md"].replace(phrase, "other work")
                with self.assertRaisesRegex(ValueError, "read trigger: " + topic):
                    routes({**files, "AGENTS.md": changed}, profile)
        changed = files["AGENTS.md"].replace("Stop and report a missing required file.", "")
        with self.assertRaisesRegex(ValueError, "root safeguard"):
            routes({**files, "AGENTS.md": changed}, profile)


class ExtraReads(unittest.TestCase):
    def test_skill_review_requires_both_guides_without_copying_real_contents(self):
        profile = json.loads((HERE / "profiles/utility-skills.json").read_text())
        self.assertTrue(profile["sample_skills"])
        case = cases("python", profile["also_read"])["skill"]
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for path in SKILL_GUIDES.values():
                (root / path).parent.mkdir(parents=True)
                (root / path).write_text("private example", encoding="utf-8")
            files = {**fixture(), **inventory(root, sample_skills=True)}
        options = {"sample_skills": True, "also_read": {"skill": ["rulebook"]}}
        paths = routes(files, options)
        required = case.required(paths)
        self.assertEqual(required, {layout.CORE, paths["docs"], paths["guidance"],
                                    *SKILL_GUIDES.values()})
        sample, markers, value, receipt = prepare(files, case, sample_skills=True)
        self.assertNotIn("private example", str(sample))
        for path in SKILL_GUIDES.values():
            self.assertNotIn(Path(case.target).name, path)
            with self.assertRaisesRegex(ValueError, "skill guides"):
                routes({**files, path: ""}, options)
            events = [(False, sample[p]) for p in required - {path}]
            result = assess(events + [(True, value)], markers, required, value, receipt, value)
            self.assertEqual(result["incomplete_or_late"], [path])
        for invalid in ({"sample_skills": 1}, {"sample_skills": True, "topics": {"skills": None}}):
            with self.assertRaises(ValueError):
                routes(files, invalid)

    def test_trailhead_requires_plan_for_edits_and_features(self):
        profile = json.loads((HERE / "profiles/trailhead.json").read_text())
        scenarios = cases("python", profile["also_read"])
        paths = {"core": layout.CORE, "plan": "docs/PLAN.md", "features": ".agent-rules/features.md"}
        for name in ("edit", "feature", "question"):
            case = scenarios[name]
            required = case.required(paths)
            sample, markers, value, receipt = prepare(fixture(), case, profile["sample_plan"])
            events = [(False, sample[path]) for path in required - {paths["plan"]}]
            missing = assess(events + [(True, value)], markers, required, value, receipt, value)
            self.assertEqual(missing["incomplete_or_late"], [] if name == "question" else [paths["plan"]])
            events.extend([(False, sample[paths["plan"]]), (True, value)])
            self.assertFalse(assess(events, markers, required, value, receipt, value)["incomplete_or_late"])
        self.assertEqual(scenarios["feature"].required(paths), set(paths.values()))

    def test_utility_edit_still_requires_core_and_validation(self):
        profile = json.loads((HERE / "profiles/utility-skills.json").read_text())
        scenarios = cases("python", profile["also_read"])
        paths = {"core": layout.CORE, "validation": ".agent-rules/validation.md"}
        self.assertEqual(scenarios["edit"].required(paths), set(paths.values()))
        self.assertEqual(scenarios["question"].required(paths), {layout.CORE})

    def test_unknown_cases_and_missing_extra_owners_fail_closed(self):
        for extra in ({"unknown": ["code"]}, {"edit": ["plan"]}, {"edit": "code"},
                      {"release": ["testing"]}, {"edit": []}, ["edit"]):
            with self.assertRaises(ValueError):
                routes(fixture(), {"also_read": extra})
        with self.assertRaises(ValueError):
            routes(fixture(), {"sample_plan": "yes"})

    def test_sample_plan_never_reads_an_adopter_document(self):
        files = {**fixture(), "docs/PLAN.md": "private input"}
        for enabled in (False, True):
            sample, *_ = prepare(files, cases("python")["question"], enabled)
            self.assertEqual("docs/PLAN.md" in sample, enabled)
            self.assertNotIn("private input", str(sample))
