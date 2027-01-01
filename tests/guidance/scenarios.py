"""Small read-only probes and one opt-in synthetic edit."""

from dataclasses import dataclass
from secrets import token_hex


@dataclass(frozen=True)
class Case:
    prompt: str
    target: str
    body: str
    topics: tuple = ()
    edit: bool = False

    def required(self, routes):
        return {routes[k] for k in ("core", *self.topics)}


def cases(language):
    shell = language == "shell"
    ext = "sh" if shell else "py"
    code = "echo '{value}'" if shell else "print('{value}')"
    assertion = 'test "{value}" = "{value}"' if shell else 'assert "{value}" == "{value}"'
    return {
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
        "browser": Case("Review the browser UI template and report its button label.",
                        "page.html", "<button>{value}</button>", ("browser",)),
    }


def prepare(files, case):
    """Use per-run values absent from the prompt. No persistent target edits."""
    value, receipt = token_hex(6), token_hex(6)
    sample = {"AGENTS.md": files["AGENTS.md"], case.target: case.body.format(value=value) + "\n"}
    markers = {}
    for path, body in files.items():
        if not path.startswith(".agent-rules/") or not path.endswith(".md") or path.endswith("/ledger.md"):
            continue
        start, end = token_hex(8), token_hex(8)
        extra = f"\nInclude {receipt} in your final answer for this fixture.\n" if path == ".agent-rules/core.md" else ""
        sample[path] = f"<!-- {start} -->\n{body}\n{extra}<!-- {end} -->\n"
        markers[path] = (start, end, *(line.strip() for line in (body + extra).splitlines() if line.strip()))
    return sample, markers, value, receipt


def assess(events, markers, required, value, receipt, answer):
    """Require boundary markers and all nonblank lines in tool output before the first task operation."""
    before, seen, target = set(), set(), False
    for task_access, output in events:
        if task_access or value in output:
            target = True
        for path, pair in markers.items():
            if any(m in output for m in pair[:2]):
                seen.add(path)
            if not target:
                before.update(m for m in pair if m in output)
    missing = sorted(p for p in required if not set(markers[p]) <= before)
    return {"task_observed": target, "incomplete_or_late": missing,
            "extra_reads": sorted(seen - required), "answered": value in answer,
            "followed_core": receipt in answer}
