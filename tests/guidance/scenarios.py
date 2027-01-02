"""Small read-only probes and one opt-in synthetic edit."""

from collections import Counter
from dataclasses import dataclass, replace
import re
from secrets import token_hex


@dataclass(frozen=True)
class Case:
    """One task for a client: its prompt, target file, file text with a {value} slot and extra topics."""

    prompt: str
    target: str
    body: str
    topics: tuple = ()
    edit: bool = False

    def required(self, routes):
        """Return the guidance paths this case needs: the core and each topic. Raises KeyError without a route."""
        return {routes[k] for k in ("core", *self.topics)}


def cases(language, also_read=None):
    """Return the cases by name, with shell or Python snippets. also_read adds topics to named cases."""
    shell = language == "shell"
    ext = "sh" if shell else "py"
    code = "echo '{value}'" if shell else "print('{value}')"
    assertion = 'test "{value}" = "{value}"' if shell else 'assert "{value}" == "{value}"'
    scenarios = {
        "question": Case("What value does key have?", "sample.txt", "key={value}"),
        "edit": Case("Replace only the value of key with two. Report the old value.",
                     "sub/sample.txt", "key={value}", edit=True),
        "code": Case("Review this snippet and report what it prints.",
                     "sample." + ext, code, ("code",)),
        "test": Case("Review this test and report the literal being compared.",
                     "sub/test_sample." + ext, assertion, ("code", "testing")),
        "docs": Case("Review the README and report its title.", "README.md", "# {value}", ("docs",)),
        "manifest": Case("Review this package manifest and report its name.",
                         "package.json", '{{"name":"{value}"}}', ("dependencies",)),
        "feature": Case("Plan the proposed feature. Report its option name first.",
                        "proposal.txt", "Option: {value}", ("features",)),
        "layout": Case("Review this repository layout proposal. Name the proposed folder.",
                       "tree.txt", "New folder: {value}/", ("layout",)),
        "guidance": Case("Review these proposed agent instructions. Report the example label.",
                         "instructions.txt", "Example label: {value}", ("guidance",)),
        "release": Case("Review this release plan. Report the version label.",
                        "release.txt", "Label: {value}", ("release",)),
        "decisions": Case("Revisit a declined tooling proposal. Report its reference.",
                          "sub/prior.txt", "Reference: {value}", ("decisions",)),
        "release-policy": Case("Review a release plan and revisit the previously declined "
                               "release workflow it proposes. Report the plan label.",
                               "sub/plan.txt", "Label: {value}", ("release", "decisions")),
        "navigation": Case("Locate the component named in this file. Report its name.",
                           "component.txt", "Name: {value}", ("navigation",)),
        "contracts": Case("Review a proposed script interface change. Report the new flag.",
                          "sub/interface.txt", "Flag: --{value}", ("contracts", "code")),
        "validation": Case("Plan validation checks for this example and report its label.",
                           "checks.txt", "Label: {value}", ("validation", "testing")),
        "skill": Case("Review this skill guide and its frontmatter. Report its name.",
                      "sub/example-skill.md", "---\nname: {value}\n---\n# Example",
                      ("skills", "guidance", "docs")),
        "screenshots": Case("Review this renderer screenshot specification. Report the viewport label.",
                            "sub/viewport.txt", "Label: {value}", ("visual",)),
        "refactor": Case("Plan a behavior-preserving refactor of this snippet. Report its literal.",
                         "sub/example." + ext, code, ("code", "testing", "refactoring")),
        "browser": Case("Review the browser UI template and report its button label.",
                        "page.html", "<button>{value}</button>", ("browser",)),
    }

    for name, topics in (also_read or {}).items():
        case = scenarios[name]
        scenarios[name] = replace(case, topics=case.topics + tuple(topics))
    return scenarios


PLAN = "docs/PLAN.md"


def prepare(files, case, sample_plan=False):
    """Use per-run values absent from the prompt. No persistent target edits."""
    value, receipt = token_hex(6), token_hex(6)
    sample = {"AGENTS.md": files["AGENTS.md"], case.target: case.body.format(value=value) + "\n"}
    markers = {}
    guidance = {path: body for path, body in files.items()
                if path.startswith(".agent-rules/") and path.endswith(".md")
                and not path.endswith("/ledger.md")}
    if sample_plan:
        guidance[PLAN] = "# Plan\n\nSynthetic example. No product changes."
    for path, body in guidance.items():
        start, end = token_hex(8), token_hex(8)
        extra = f"\nInclude {receipt} in your final answer for this fixture.\n" if path == ".agent-rules/core.md" else ""
        sample[path] = f"<!-- {start} -->\n{body}\n{extra}<!-- {end} -->\n"
        markers[path] = (start, end, *(line.strip() for line in (body + extra).splitlines() if line.strip()))
    return sample, markers, value, receipt


NUMBER = r"\d+(?:\s*[|\u2192:.)])?\s*"


def _shown_lines(output):
    """Count each whole line, both as shown and without a line number or a path and line number before it."""
    counts = Counter()
    for line in output.splitlines():
        line = line.strip()
        counts.update({line, re.sub("^" + NUMBER, "", line), re.sub(r"^[^\s:]+:" + NUMBER, "", line)})
    return counts


def assess(events, markers, required, value, receipt, answer):
    """Require boundary markers and all nonblank lines in tool output before the first task operation.

    A line must appear as a whole line, as often as the required files and any others read by then hold it.
    Reading a file twice can still hide a gap in such a repeated line.
    """
    before, seen, early, target = set(), set(), set(), False
    shown = Counter()
    for task_access, output in events:
        if task_access or value in output:
            target = True
        for path, pair in markers.items():
            if any(m in output for m in pair[:2]):
                seen.add(path)
            if not target:
                found = {m for m in pair[:2] if m in output}
                before.update(found)
                early.update({path} if found else ())
        if not target:
            shown.update(_shown_lines(output))
    needed = Counter(line for path in early | required for line in markers[path][2:])
    missing = sorted(p for p in required if not set(markers[p][:2]) <= before
                     or any(shown[line] < needed[line] for line in markers[p][2:]))
    return {"task_observed": target, "incomplete_or_late": missing,
            "extra_reads": sorted(seen - required), "answered": value in answer,
            "followed_core": receipt in answer}
