r"""Check a reviewed inventory without opening files or following links.

From the kit folder run python3 -I -B -m doctest scripts/layout.py.
For real inventories use python3 -I -B as in the deployment guide to
avoid writing unlisted bytecode files into the kit.
Supply repository-relative POSIX paths and UTF-8 text, using None for
symlinks (including linked rule directories) and for a personal
CLAUDE.local.md, whose text stays private. Include every guidance file,
client rule, tracked record, owner and SKILL.md in a confirmed skill folder.
Keep any unrelated files out.
A nonempty result fails the check, except for the open questions named in
the bootstrap's Phase 5. The examples use synthetic inputs.

>>> root, topic, nested = "AGENTS.md", ".agent-rules/python.md", "api/AGENTS.md"
>>> required = "## Required on every task\n" + REMINDER + "\n\n" + CORE_READ + "\n"
>>> heading = "## File-specific guidance\n"
>>> maintenance = "Before changing guidance, you must read `" + MAINTENANCE + "`.\n"
>>> python = "Before editing Python files, you must read [Python](" + topic + ").\n"
>>> api = "Before editing files under api/, you must read `api/AGENTS.md`.\n"
>>> core = required + heading + maintenance + python + api
>>> files = {root: core, CORE: "Verify assumptions.", MAINTENANCE: "Keep imports current.", topic: "# Python\n",
...          nested: "Keep API compatibility.", "CLAUDE.md": "@AGENTS.md\n",
...          "api/CLAUDE.md": "@AGENTS.md\n"}
>>> def check(changes, **options):
...     return layout_problems({**files, **changes}, claude=True, **options)
>>> check({})
[]
>>> layout_problems({root: required + heading + maintenance, CORE: "Check scope.",
...                  MAINTENANCE: "Keep imports current."}, claude=False)
[]
>>> for replacement in ("", "Open the link.", "<!-- " + REMINDER + " -->",
...                     "~~~\n" + REMINDER + "\n~~~", "Only if editing: " + REMINDER,
...                     REMINDER + "\n" + REMINDER, "See the guide.\n" + REMINDER):
...     assert check({root: core.replace(REMINDER, replacement)}) == ["invalid opening reminder: AGENTS.md"]
>>> check({root: core.replace(REMINDER, "").replace(CORE_READ, CORE_READ + "\n" + REMINDER)})
['invalid opening reminder: AGENTS.md']
>>> check({root: core + "- " + REMINDER.replace("callers", "\n  callers")})
['invalid opening reminder: AGENTS.md']
>>> check({CORE: None})
['missing guidance: .agent-rules/core.md']
>>> check({CORE: "  \n"})
['missing guidance: .agent-rules/core.md']
>>> check({root: core.replace(required, "")})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: core.replace("\n\n", "\n", 1)})
['invalid opening reminder: AGENTS.md']
>>> check({root: core.replace("Before every task", "Before editing Python")})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: core.replace(" in full.", " if needed.")})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: core.replace("Required on every task", "Optional")})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: "~~~\n" + required + "~~~\n" + core[len(required):]})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: "<!--\n" + required + "-->\n" + core[len(required):]})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: required + core})
['duplicate read: .agent-rules/core.md', 'invalid opening reminder: AGENTS.md']
>>> check({root: core + "Before editing, you must read `.agent-rules/core.md`.\n"})
['duplicate read: .agent-rules/core.md']
>>> check({root: core[len(required):] + "Before editing, you must read `.agent-rules/core.md`.\n"})
['missing unconditional read: .agent-rules/core.md']
>>> check({root: core + "## Other\nYou must read [Core](.agent-rules/core.md).\n"})
['duplicate read: .agent-rules/core.md']
>>> legacy = "Approved full root rules.\n" + core[len(required):]
>>> retained = {root: legacy, MAINTENANCE: files[MAINTENANCE], topic: files[topic], nested: files[nested]}
>>> approved = sha256(legacy.encode()).hexdigest()
>>> layout_problems(retained, claude=False)
['missing guidance: .agent-rules/core.md', 'missing unconditional read: .agent-rules/core.md']
>>> def prior(changes):
...     return layout_problems({**retained, **changes}, claude=False, retained_root_sha256=approved)
>>> prior({})
[]
>>> prior({root: legacy.replace("Approved full root rules.", "See elsewhere.")})
['retained root drift: AGENTS.md']
>>> prior({CORE: "Unexpected second copy."})
['unexpected separate core: .agent-rules/core.md']
>>> prior({topic: None})
['missing guidance: .agent-rules/python.md']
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
>>> check({root: core.replace(python, "    <!-- example -->" + python)})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, python.replace("must read", "must <!-- note -->read"))})
[]
>>> check({root: core.replace("## File", "## <!-- note -->File")})
[]
>>> check({root: core.replace("## File", "##\t<!-- note --> File")})
[]
>>> check({root: core.replace(python, "## <!-- note -->\n" + python)})
['missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace(python, "##\n" + python)})
['missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace(python, "##<!-- note -->\n" + python)})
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
>>> check({root: required + heading + maintenance + api})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, "See `.agent-rules/python.md`.\n")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("[Python](.agent-rules/python.md)", "[`.agent-rules/python.md`](gone.md)")})
['missing read: .agent-rules/python.md', 'unexpected read: gone.md']
>>> check({root: core.replace(api, "")})
['missing read: api/AGENTS.md']
>>> check({root: core.replace(heading, "## Reference\n")})
['missing read: .agent-rules/ai-guidance/maintenance.md', 'missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace("## File", "##<!-- x -->File")})
['missing read: .agent-rules/ai-guidance/maintenance.md', 'missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace("## File", "##<!-- x --> File")})
['missing read: .agent-rules/ai-guidance/maintenance.md', 'missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace("File-specific", "File-<!-- x -->specific")})
['missing read: .agent-rules/ai-guidance/maintenance.md', 'missing read: .agent-rules/python.md', 'missing read: api/AGENTS.md']
>>> check({root: core.replace(python, python.replace("must read", "must<!-- x -->read"))})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace(python, python.replace("must", "mu<!-- x -->st"))})
['missing read: .agent-rules/python.md']
>>> def check_path(path, written):
...     rule = ".agent-rules/" + path
...     instruction = "You must read `.agent-rules/" + written + "`.\n"
...     return check({root: core.replace(python, python + instruction), rule: "Notes."})
>>> check_path("release notes.md", "release notes.md")
[]
>>> check_path("release notes.md", "release<!-- x -->notes.md")
['missing read: .agent-rules/release notes.md']
>>> check_path("releasenotes.md", "release<!-- x -->notes.md")
['missing read: .agent-rules/releasenotes.md']
>>> check_path("release notes.md", "release <!-- x -->notes.md")
['missing read: .agent-rules/release notes.md']
>>> check_path("notes.md", "notes.md<!-- x -->")
['missing read: .agent-rules/notes.md']
>>> check({root: core.replace("python.md", "py<!-- x -->thon.md")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("](", "](<!-- x -->")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("](", "]<!-- x -->(")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("](", "]<!-- x --><!-- y -->(")})
['missing read: .agent-rules/python.md']
>>> check({root: core.replace("](", "<!-- label -->](")})
[]
>>> check({"CLAUDE.md": "See @AGENTS.md"})
['broken import: CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md<!-- comment -->"})
['broken import: CLAUDE.md']
>>> check({"api/CLAUDE.md": "@AGENTS.md <!-- comment -->"})
['broken import: api/CLAUDE.md']
>>> check({"CLAUDE.md": "<!-- before -->@AGENTS.md"})
['broken import: CLAUDE.md']
>>> check({"api/CLAUDE.md": "<!-- first\n-->@AGENTS.md"})
['broken import: api/CLAUDE.md']
>>> check({"api/CLAUDE.md": "<!-- first -->\n@AGENTS.md\n"})
[]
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
>>> check({"CLAUDE.md": "Client only."})
['broken import: CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\n\nClient only."})
[]
>>> check({"CLAUDE.md": None})
['broken import: CLAUDE.md']
>>> check({"CLAUDE.md": "\n"})
['missing import: CLAUDE.md']
>>> check({"web/AGENTS.md": "Rules.", root: core + "You must read `web/AGENTS.md`.\n"})
['missing import: web/CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\n@AGENTS.md\n"})
['duplicate import: CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\nAlso see @./AGENTS.md.\n"})
['duplicate import: CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\n@api/AGENTS.md\n"})
['duplicate import: CLAUDE.md']
>>> check({"api/CLAUDE.md": "@AGENTS.md\n@../AGENTS.md\n"})
['duplicate import: api/CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\nThe line `@AGENTS.md` loads it. See @docs/usage.md.\n"})
[]
>>> check({".claude/CLAUDE.md": "@../AGENTS.md", "CLAUDE.local.md": "@AGENTS.md"})
['duplicate import: .claude/CLAUDE.md', 'duplicate import: CLAUDE.local.md']
>>> check({".claude/CLAUDE.md": "@../AGENTS.md", "CLAUDE.md": ""})
['broken import: .claude/CLAUDE.md', 'missing import: CLAUDE.md']
>>> check({"CLAUDE.md": "@AGENTS.md\nRun `cat @AGENTS.md now` or `` cat @AGENTS.md ``.\n"})
[]
>>> check({"CLAUDE.local.md": "@api/AGENTS.md"})
['duplicate import: CLAUDE.local.md']
>>> check({"CLAUDE.local.md": None})
[]
>>> def nested_import(prefix, text=None):
...     paths = files.copy()
...     paths[root] = core.replace("`api/", "`" + prefix)
...     paths[prefix + "AGENTS.md"] = paths.pop(nested)
...     del paths["api/CLAUDE.md"]
...     if text is not None:
...         paths[prefix + "CLAUDE.md"] = text
...     return layout_problems(paths, claude=True)
>>> nested_import("./api/", "@AGENTS.md\n")
[]
>>> nested_import("./api/", "@AGENTS.md\n@AGENTS.md\n")
['duplicate import: ./api/CLAUDE.md']
>>> nested_import("api//", "@AGENTS.md\n")
[]
>>> nested_import("api//")
['missing import: api//CLAUDE.md']
>>> nested_import("api//", "@AGENTS.md\n@AGENTS.md\n")
['duplicate import: api//CLAUDE.md']
>>> nested_import("./lib/api///", "@AGENTS.md\n@./AGENTS.md\n")
['duplicate import: ./lib/api///CLAUDE.md']
>>> shared = {path: text for path, text in files.items() if not path.endswith("CLAUDE.md")}
>>> layout_problems(shared, claude="native")
[]
>>> layout_problems(shared, claude=True)
['missing import: CLAUDE.md', 'missing import: api/CLAUDE.md']
>>> layout_problems(files, claude="native")
['blocks native discovery: CLAUDE.md', 'blocks native discovery: api/CLAUDE.md']
>>> def native(changes, **options):
...     return layout_problems({**shared, **changes}, claude="native", **options)
>>> native({".claude/CLAUDE.md": "Client only.", "web/CLAUDE.local.md": "Mine."})
['blocks native discovery: .claude/CLAUDE.md', 'blocks native discovery: web/CLAUDE.local.md']
>>> native({"CLAUDE.local.md": None})
['blocks native discovery: CLAUDE.local.md']
>>> native({".claude/rules/plans.md": "Client only."})
[]
>>> native({topic: ""})
['missing guidance: .agent-rules/python.md']
>>> native({}, skill_dirs=["skills/export"])
['missing skill entry: skills/export/SKILL.md']
>>> native({"ai-guidance.lock.json": "{}"})
['unresolved legacy record: ai-guidance.lock.json']
>>> native({}, tracked=True)
['missing record: .agent-rules/ai-guidance/ai-guidance.lock.json', 'missing record: .agent-rules/ai-guidance/ledger.md']
>>> native({root: core.replace(api, "")})
['missing read: api/AGENTS.md']
>>> native({".claude/rules/python.md": files[topic]})
['shared copy: .claude/rules/python.md']
>>> bad = {**shared, root: core.replace(api, ""), nested: "", "ai-guidance.lock.json": "{}",
...        ".claude/rules/python.md": files[topic]}
>>> options = dict(tracked=True, skill_dirs=["skills/export"])
>>> layout_problems(bad, claude=False, **options) == layout_problems(bad, claude="native", **options)
True
>>> layout_problems(shared, claude="Native")
Traceback (most recent call last):
ValueError: claude must be True, False or 'native', not 'Native'
>>> for number in (0, 0.0, 1, 1.0):
...     try:
...         layout_problems(shared, claude=number)
...     except ValueError as error:
...         print(error)
claude must be True, False or 'native', not 0
claude must be True, False or 'native', not 0.0
claude must be True, False or 'native', not 1
claude must be True, False or 'native', not 1.0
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
>>> files[topic] = block + "#<!-- x -->Next\nChanged\n"
>>> tracked(sha256=sha256(block.encode()).hexdigest())
['owner drift: .agent-rules/python.md']
>>> tracked(sha256=sha256(files[topic].encode()).hexdigest())
[]
>>> files[topic] = block + "#<!-- x --> Next\nChanged\n"
>>> tracked(sha256=sha256(block.encode()).hexdigest())
['owner drift: .agent-rules/python.md']
>>> files[topic] = block + "# <!-- note -->\nChanged\n"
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
>>> valid = "---\nname: export\ndescription: Exports the page. Use to save it as PDF.\n---\n# Export\n"
>>> def skill(name, *others, text=valid):
...     inventory = {"skills/export/" + path: "Notes." for path in others}
...     return check({**inventory, "skills/export/" + name: text}, skill_dirs=["skills/export"])
>>> check({}, skill_dirs=["skills/export"])
['missing skill entry: skills/export/SKILL.md']
>>> skill("README.md", "scripts/export.py", "docs/SKILL.md")
['missing skill entry: skills/export/SKILL.md']
>>> skill("skill.md")
['missing skill entry: skills/export/SKILL.md']
>>> skill("SKILL.md", text="\n")
['missing skill entry: skills/export/SKILL.md']
>>> skill("SKILL.md", text=None)
['missing skill entry: skills/export/SKILL.md']
>>> skill("SKILL.md")
[]
>>> skill("SKILL.md", text=valid + "Run this step.\n```python\nprint(1)\n```\n" * 500)
[]
>>> skill("SKILL.md", "agents/openai.yaml", "tools/run.py", "notes.md")
[]
>>> check({"SKILL.md": "Export the page."}, skill_dirs=["."])
[]
>>> check({}, skill_dirs=[".", "skills/export/"])
['missing skill entry: SKILL.md', 'missing skill entry: skills/export/SKILL.md']
>>> check({"skills/README.md": "Not a skill."})
[]
"""

import json
import re
from hashlib import sha256
from posixpath import basename, dirname, join, normpath

CORE = ".agent-rules/core.md"
REMINDER = ("A link never proves that a file loaded. Open it. Read adjoining files, "
            "callers and the documents that refer to the change.")
CORE_READ = f"Before every task, you must read `{CORE}` in full."
RECORDS = ".agent-rules/ai-guidance/"
MAINTENANCE = RECORDS + "maintenance.md"
LOCK = RECORDS + "ai-guidance.lock.json"
LEDGER = RECORDS + "ledger.md"
CLIENT_DIRS = (".claude/rules", ".github/instructions", ".cursor/rules", ".agents/rules")
CLAUDE_FILES = ("CLAUDE.md", "CLAUDE.local.md")


def _outside_comments(line, in_comment):
    """Keep visible text and the offsets where a comment interrupted it."""
    parts = []
    cuts = set()
    length = 0
    start = 0
    while True:
        marker = "-->" if in_comment else "<!--"
        end = line.find(marker, start)
        if not in_comment:
            span = line[start:] if end == -1 else line[start:end]
            if span:
                parts.append(span)
                length += len(span)
            if end != -1:
                cuts.add(length)  # Even a trailing comment can touch a heading marker.
        if end == -1:
            return "".join(parts), cuts, in_comment
        start = end + len(marker)
        in_comment = not in_comment


def _active_lines(text):
    """Keep original lines for imports and visible text for Markdown checks."""
    fence = None
    comment = False
    for index, original in enumerate(text.split("\n")):
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"\s*", original):
                fence = None
            continue
        line, cuts, comment = _outside_comments(original, comment)
        if not line or line.startswith(("    ", "\t")):
            continue
        indent = len(line) - len(line.lstrip(" "))
        line = line[indent:]
        cuts = {i - indent for i in cuts if i > indent}
        opening = re.match(r"`{3,}|~{3,}", line[:min(cuts, default=len(line))])
        if opening:
            fence = opening[0] + opening[0][0] + "*"
            comment = False  # Comment markers in the fence's info string are literal.
        else:
            yield index, original, line, cuts


def _heading(line, cuts):
    """An empty or split title still ends a section, but cannot identify an owner."""
    marker = re.match(r"#{1,6}(?=[ \t]|$)", line)
    if not marker or any(i <= marker.end() for i in cuts):
        return None
    title = line[marker.end():].strip(" \t")
    split = any(not line[i - 1].isspace() and not line[i].isspace() for i in cuts if i < len(line))
    return marker.end(), title if title and not split else None


def _valid_opening(text):
    """Check the two visible opening paragraphs, separated by a blank line, in their own section."""
    visible = [(index, original.strip()) for index, original, line, _ in _active_lines(text) if line.strip()]
    lines = [line for _, line in visible]
    heading = "## Required on every task"
    if lines.count(heading) != 1 or " ".join(" ".join(lines).split()).count(REMINDER) != 1:
        return False
    start = lines.index(heading) + 1
    if lines[start:start + 2] != [REMINDER, CORE_READ]:
        return False
    between = text.split("\n")[visible[start][0] + 1:visible[start + 1][0]]
    return any(not line.strip() for line in between)


def _read_targets(root_text):
    section = None
    for _, _, line, cuts in _active_lines(root_text):
        heading = _heading(line, cuts)
        if heading and heading[0] <= 2:
            section = heading
        if section == (2, "Required on every task") and line.rstrip() == CORE_READ and not cuts:
            yield CORE, True
        else:
            # Keep each word and the path including its delimiters (even "](") intact.
            match = re.search(r"\b(must) (read)\s+(?:(`[^`]+`)|\[[^\]]*(\]\([^)]*\)))", line, re.I)
            if match and not any(start < i < end for start, end in match.regs[1:] for i in cuts):
                target = match[3][1:-1] if match[3] else match[4][2:-1]
                path = target.partition("#")[0]
                if path == CORE or section == (2, "File-specific guidance"):
                    yield path, False


def _import_problems(files, entries):
    """Check that each shared entry point has one import, in the CLAUDE.md beside it."""
    targets = {normpath(entry) for entry in entries}  # Inventory paths can start with "./".
    # Keep the exact inventory prefix, including repeated separators, for sibling lookups.
    required = {entry[:-len("AGENTS.md")] + "CLAUDE.md" for entry in entries}
    imports = {}
    for path in required | {path for path in files if basename(path) in CLAUDE_FILES}:
        standalone = 0
        reached = []
        for _, original, line, _ in _active_lines(files.get(path, "") or ""):
            standalone += original.strip() == "@AGENTS.md"
            prose = re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", "", line)
            for target in re.findall(r"(?<!\S)@(\S+)", prose):
                target = normpath(join(dirname(path), target.rstrip(".,;:)")))
                if target in targets:
                    reached.append(target)
        imports[path] = standalone, reached
    delivered = {normpath(join(dirname(path), "AGENTS.md")) for path in required if imports[path][0]}
    for path, (standalone, reached) in imports.items():
        text = files.get(path, "")
        if path not in required:
            if delivered.intersection(reached):
                yield "duplicate import: " + path
            elif reached or standalone:
                yield "broken import: " + path
        elif text is not None and not text.strip():
            yield "missing import: " + path
        elif not standalone:
            yield "broken import: " + path
        elif len(reached) > 1:
            yield "duplicate import: " + path


def _owner_problem(files, owner):
    path = owner["path"]
    text = files.get(path)
    if not text:
        return "missing owner: " + path
    section = owner["section"]
    if section is not None:
        headings = []
        for index, _, line, cuts in _active_lines(text):
            heading = _heading(line, cuts)
            if heading:
                headings.append((index, *heading))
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


def layout_problems(inventory, *, claude, tracked=False, client_dirs=CLIENT_DIRS, skill_dirs=(),
                    retained_root_sha256=None):
    """Return structural failures for the supplied guidance inventory.

    Set claude to the delivery the approved plan records for Claude Code:

    - True requires one standalone @AGENTS.md import in the CLAUDE.md beside
      every AGENTS.md. Use it while any workflow needs the import or native
      loading is unverified. A missing import in a project that has none then
      marks an open delivery choice. It is no reason to add the file. A broken
      import for a client file that stays without one is an open choice too.
    - "native" expects no import and reports each project CLAUDE.md or
      CLAUDE.local.md, because by default one stops Claude Code reading
      AGENTS.md itself. A personal CLAUDE.local.md does that only in its
      owner's sessions. A pass does not show that a session loaded anything.
    - False skips both checks. Use it only if Claude Code is not selected.

    Any other value raises ValueError. Every other check is the same for all
    three. Set tracked for tracked adoption. Pass all client rule directories
    if extending the defaults. List confirmed skill folders in skill_dirs to
    check that each has its own nonempty SKILL.md. That option checks nothing
    else about a skill's layout or content. Handles simple Markdown headings
    starting with #, standalone imports and one path after 'must read'.
    Review other Markdown, scopes, anchors, partial copies, imports that pass
    through another file and critical clauses separately. Malformed lock data
    can raise ValueError, KeyError or TypeError and must stop verification.

    Only for a separately approved retained root, pass the SHA-256 of the
    independently reviewed complete root (UTF-8, LF). This checks the old
    route only. Never derive the expected digest from the file under test.
    """
    if not isinstance(claude, bool) and not (isinstance(claude, str) and claude == "native"):
        raise ValueError(f"claude must be True, False or 'native', not {claude!r}")
    files = {path: text.replace("\r\n", "\n").replace("\r", "\n") if text is not None else None
             for path, text in inventory.items()}
    problems = []
    root = "AGENTS.md"
    entries = {root} | {path for path in files if path.endswith("/AGENTS.md")}
    rules = {MAINTENANCE} | {path for path in files if path.startswith(".agent-rules/")
                             and path.endswith(".md") and path != LEDGER}
    if retained_root_sha256 is None:
        rules.add(CORE)
    else:
        if CORE in files:
            problems.append("unexpected separate core: " + CORE)
        if sha256((files.get(root) or "").encode()).hexdigest() != retained_root_sha256:
            problems.append("retained root drift: " + root)
    for path in entries | rules:
        if not (files.get(path) or "").strip():
            problems.append("missing guidance: " + path)
    for folder in skill_dirs:
        entry = normpath(join(folder, "SKILL.md"))
        if not (files.get(entry) or "").strip():
            problems.append("missing skill entry: " + entry)
    if claude == "native":
        problems.extend("blocks native discovery: " + path for path in files
                        if basename(path) in CLAUDE_FILES)
    elif claude:
        problems.extend(_import_problems(files, entries))

    expected = (entries | rules) - {root}
    seen = set()
    has_core_read = False
    for target, unconditional in _read_targets(files.get(root) or ""):
        if unconditional:
            has_core_read = True
        if target not in expected:
            problems.append("unexpected read: " + target)
        if target in seen:
            problems.append("duplicate read: " + target)
        seen.add(target)
    problems.extend("missing read: " + path for path in expected - seen - {CORE})
    if retained_root_sha256 is None and not has_core_read:
        problems.append("missing unconditional read: " + CORE)
    elif retained_root_sha256 is None and not _valid_opening(files[root]):
        problems.append("invalid opening reminder: " + root)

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
