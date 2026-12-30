r"""Check a reviewed inventory without opening files or following links.

From the kit folder run python3 -I -B -m doctest scripts/layout.py.
For real inventories use python3 -I -B as in the deployment guide to
avoid writing unlisted bytecode files into the kit.
Supply repository-relative POSIX paths and UTF-8 text, using None for
symlinks (including linked rule directories). Include every guidance file,
client rule, tracked record and owner. Keep any unrelated files out.
A nonempty result fails the check. The examples use synthetic inputs.

>>> root, topic, nested = "AGENTS.md", ".agent-rules/python.md", "api/AGENTS.md"
>>> heading = "## File-specific guidance\n"
>>> maintenance = "Before changing guidance, you must read `" + MAINTENANCE + "`.\n"
>>> python = "Before editing Python files, you must read [Python](" + topic + ").\n"
>>> api = "Before editing files under api/, you must read `api/AGENTS.md`.\n"
>>> core = heading + maintenance + python + api
>>> files = {root: core, MAINTENANCE: "Keep imports current.", topic: "# Python\n",
...          nested: "Keep API compatibility.", "CLAUDE.md": "@AGENTS.md\n",
...          "api/CLAUDE.md": "@AGENTS.md\n"}
>>> def check(changes, **options):
...     return layout_problems({**files, **changes}, claude=True, **options)
>>> check({})
[]
>>> layout_problems({root: heading + maintenance, MAINTENANCE: "Keep imports current."}, claude=False)
[]
>>> check({".claude/rules/python.md": "Claude-only settings."})
[]
>>> check({root: core.replace(python, "~~~\n" + python + "~~~\n")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(maintenance, "<!-- " + maintenance + "-->\n")})
['missing read: .agent-rules/ai-guidance/maintenance.md']
>>> def hidden(line):
...     return "<!-- first --> <!--\n" + line + "-->\n"
>>> check({root: core.replace(python, hidden(python))})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, "## Notes <!-- owner -->\n" + python)})
['missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace(python, "<!-- owner --> <!-- label --> ## Notes\n" + python)})
['missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace(python, "<!-- owner --> " + python)})
[]
>>> check({root: core.replace(python, python.rstrip() + " <!-- owner -->\n")})
[]
>>> check({root: core.replace(python, "<!-- notes\n--> " + python)})
[]
>>> check({root: core.replace(python, "```md\n<!--\n```\n" + python)})
[]
>>> check({root: core.replace(python, "<!-- notes\n-->~~~\n" + python + "~~~\n")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, "~~~md <!--\n" + python + "~~~\n")})
['missing read: .agent-rules/python.md']
>>> check({root: core + api})
['duplicate read: api/AGENTS.md']
>>> check({root: core + "You must read `missing/AGENTS.md`.\n"})
['unexpected read: missing/AGENTS.md']
>>> check({topic: None})
['missing guidance: .agent-rules/python.md']
>>> check({root: heading + maintenance + api})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, "See `.agent-rules/python.md`.\n")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("[Python](.agent-rules/python.md)", "[`.agent-rules/python.md`](gone.md)")})
['missing read: .agent-rules/python.md', 'unexpected read: gone.md']
>>> check({root: core.replace(api, "")})
['missing read: api/AGENTS.md']
>>> check({root: core.replace(heading, "## Reference\n")})
['missing read: .agent-rules/ai-guidance/maintenance.md', 'missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({"CLAUDE.md": "See @AGENTS.md"})
['broken import: CLAUDE.md']
>>> check({"api/CLAUDE.md": "@../AGENTS.md"})
['broken import: api/CLAUDE.md']
>>> check({"api/CLAUDE.md": hidden("@AGENTS.md\n")})
['broken import: api/CLAUDE.md']
>>> check({"api/CLAUDE.md": "@AGE<!-- split -->NTS.md"})
['broken import: api/CLAUDE.md']
>>> check({"api/CLAUDE.md": "See <!-- note --> @AGENTS.md"})
['broken import: api/CLAUDE.md']
>>> check({"old/CLAUDE.md": "@AGENTS.md", "sub/api/CLAUDE.md": "Client only.\n@AGENTS.md"})
['broken import: old/CLAUDE.md', 'broken import: sub/api/CLAUDE.md']
>>> check({"old/CLAUDE.md": "Client only.", "sub/api/CLAUDE.md": "```\n@AGENTS.md\n```"})
[]
>>> check({"CLAUDE.md": "```\n@AGENTS.md\n```"})
['broken import: CLAUDE.md']
>>> check({".github/instructions/other.instructions.md": files[topic]})
['shared copy: .github/instructions/other.instructions.md']
>>> check({".claude/rules": None})
['linked client rule: .claude/rules']
>>> check({".claude/rules/python.md": "---\npaths: *.py\n---\n# Python\n"})
['shared copy: .claude/rules/python.md']
>>> check({}, tracked=True)
['missing record: .agent-rules/ai-guidance/ai-guidance.lock.json', 'missing record: .agent-rules/ai-guidance/ledger.md']
>>> check({"ai-guidance.lock.json": "{}"})
['unresolved legacy record: ai-guidance.lock.json']
>>> owner = {"path": topic, "section": "Python", "sha256": sha256(b"# Python\n").hexdigest()}
>>> def tracked(**change):
...     lock = {"rules": {"R05": {"owners": [{**owner, **change}]}}}
...     return check({LOCK: json.dumps(lock), LEDGER: "Approved."}, tracked=True)
>>> tracked()
[]
>>> tracked(section=None)
[]
>>> block = "# Python\n## Detail\nKeep this.\n\n"
>>> files[topic] = block.replace("\n", "\r\n") + "# Other\n"
>>> tracked(sha256=sha256(block.encode()).hexdigest())
[]
>>> files[topic] = block + "# Other <!-- owner -->\n"
>>> tracked(sha256=sha256(block.encode()).hexdigest())
[]
>>> files[topic] = hidden("# Python\n")
>>> tracked()
['missing or ambiguous heading: .agent-rules/python.md (Python)']
>>> tracked(sha256=sha256(b"# Python\n-->\n").hexdigest())
['missing or ambiguous heading: .agent-rules/python.md (Python)']
>>> files[topic] = "# Python <!-- owner -->\nBody <!-- keep in digest -->\n"
>>> tracked(sha256=sha256(files[topic].encode()).hexdigest())
[]
>>> tracked(sha256=sha256(b"# Python\nBody\n").hexdigest())
['owner drift: .agent-rules/python.md']
>>> files[topic] = "# Python\n# Python\n"
>>> tracked()
['missing or ambiguous heading: .agent-rules/python.md (Python)']
>>> files[topic] = "# Python\n"
>>> tracked(path="old.md")
['missing owner: old.md']
>>> tracked(section="Old")
['missing or ambiguous heading: .agent-rules/python.md (Old)']
>>> tracked(sha256="0" * 64)
['owner drift: .agent-rules/python.md']
"""

import json
import re
from hashlib import sha256

RECORDS = ".agent-rules/ai-guidance/"
MAINTENANCE = RECORDS + "maintenance.md"
LOCK = RECORDS + "ai-guidance.lock.json"
LEDGER = RECORDS + "ledger.md"
CLIENT_DIRS = (".claude/rules", ".github/instructions", ".cursor/rules", ".agents/rules")


def _outside_comments(line, in_comment):
    """Keep visible spans separate so a comment cannot splice a path or import."""
    parts = []
    start = 0
    while True:
        marker = "-->" if in_comment else "<!--"
        end = line.find(marker, start)
        if not in_comment:
            span = line[start:] if end == -1 else line[start:end]
            if span:
                if parts and not parts[-1][-1].isspace() and not span[0].isspace():
                    parts.append(" ")
                parts.append(span)
        if end == -1:
            return "".join(parts), in_comment
        start = end + len(marker)
        in_comment = not in_comment


def _active_lines(text):
    """Yield line numbers and text outside fenced examples and HTML comments."""
    fence = None
    comment = False
    for index, line in enumerate(text.split("\n")):
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"\s*", line):
                fence = None
            continue
        if comment or "<!--" in line:
            line, comment = _outside_comments(line, comment)
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1] + opening[1][0] + "*"
            comment = False  # Comment markers in the fence's info string are literal.
        elif line and not line.startswith(("    ", "\t")):
            yield index, line.lstrip(" ")


def _read_targets(core):
    in_section = False
    for _, line in _active_lines(core):
        if re.match(r"^#{1,2}\s", line):
            in_section = line.rstrip() == "## File-specific guidance"
        if in_section:
            match = re.search(r"\bmust read\s+(?:`([^`]+)`|\[[^\]]*\]\(([^)]*)\))", line, re.I)
            if match:
                yield (match[1] or match[2]).partition("#")[0]


def _owner_problem(files, owner):
    path = owner["path"]
    text = files.get(path)
    if not text:
        return "missing owner: " + path
    section = owner["section"]
    if section is not None:
        headings = []
        for index, line in _active_lines(text):
            match = re.fullmatch(r"(#{1,6})[ \t]+(.+)", line)
            if match:
                headings.append((index, len(match[1]), match[2].rstrip()))
        matches = [(i, level) for i, level, title in headings if title == section]
        if len(matches) != 1:
            return f"missing or ambiguous heading: {path} ({section})"
        start, level = matches[0]
        end = next((i for i, depth, _ in headings if i > start and depth <= level), None)
        text = "\n".join(text.split("\n")[start:end])
        if end is not None:
            text += "\n"
    if sha256(text.encode("utf-8")).hexdigest() != owner["sha256"]:
        return "owner drift: " + path
    return None


def layout_problems(inventory, *, claude, tracked=False, client_dirs=CLIENT_DIRS):
    """Return structural failures for the supplied guidance inventory.

    Set claude for Claude Code and tracked for tracked adoption. Pass all
    client rule directories if extending the defaults. Handles simple
    Markdown headings starting with #, standalone imports and one path after
    'must read'. Review other Markdown, scopes, anchors, partial copies and
    critical clauses separately. Malformed lock data can raise ValueError,
    KeyError or TypeError and must stop verification.
    """
    files = {path: text.replace("\r\n", "\n").replace("\r", "\n") if text is not None else None
             for path, text in inventory.items()}
    problems = []
    root = "AGENTS.md"
    entries = {root} | {path for path in files if path.endswith("/AGENTS.md")}
    rules = {MAINTENANCE} | {path for path in files if path.startswith(".agent-rules/")
                             and path.endswith(".md") and path != LEDGER}
    for path in entries | rules:
        if not (files.get(path) or "").strip():
            problems.append("missing guidance: " + path)
    if claude:
        required = {path[:-len(root)] + "CLAUDE.md" for path in entries}
        pointers = {path for path in files if path.endswith("/CLAUDE.md")}
        for pointer in required | pointers:
            lines = _active_lines(files.get(pointer) or "")
            imports = sum(line.strip() == "@AGENTS.md" for _, line in lines)
            if imports != (1 if pointer in required else 0):
                problems.append("broken import: " + pointer)

    expected = (entries | rules) - {root}
    seen = set()
    for target in _read_targets(files.get(root) or ""):
        if target not in expected:
            problems.append("unexpected read: " + target)
        if target in seen:
            problems.append("duplicate read: " + target)
        seen.add(target)
    problems.extend("missing read: " + path for path in expected - seen)

    shared = {files[path].strip() for path in entries | rules if files.get(path)}
    for path, text in files.items():
        if any("/" + folder + "/" in "/" + path + "/" for folder in client_dirs):
            if text is None:
                problems.append("linked client rule: " + path)
            elif text.strip() in shared or re.sub(
                r"\A---\n.*?\n---\n", "", text, flags=re.S
            ).strip() in shared:
                problems.append("shared copy: " + path)

    if "ai-guidance.lock.json" in files:
        problems.append("unresolved legacy record: ai-guidance.lock.json")
    if tracked or LOCK in files or LEDGER in files:
        for path in (LOCK, LEDGER):
            if not (files.get(path) or "").strip():
                problems.append("missing record: " + path)
        if files.get(LOCK):
            for entry in json.loads(files[LOCK])["rules"].values():
                for owner in entry["owners"]:
                    problem = _owner_problem(files, owner)
                    if problem:
                        problems.append(problem)
    return sorted(set(problems))
