# AI Guidance Toolkit deployment guide

For the person who installs the kit and runs it on target repositories. The
repository's README is the entrance: what the kit is and a quick start. This
guide holds the detail for each path after that. Agents running the skill do not
need this file; [SKILL.md](SKILL.md) says what they read.

## Install the skill

The skill is this folder: [SKILL.md](SKILL.md) and the files it reads. Install
it once per machine as a **personal** skill, from a release tag. Nothing is added
to any target repository or to your agent settings. The two methods below are
equal; each run verifies the installed copy's release itself, against its
[CHECKSUMS](CHECKSUMS) file or its git tag. Replace `vX.Y.Z` with a release from
the [changelog](CHANGELOG.md).

Install it at user level, never as a project skill inside a target repository:
that would put the whole kit into the target. Do not install the bootstrap as
always-on project instructions either; see
[always-on and on-demand](#always-on-and-on-demand).

**With the `skills` command.** Needs Node.js 22.20 or later and git installed;
the command runs git itself, so you type no git commands:

```sh
npx skills@1.7.4 add Haybash/ai-guidance-toolkit#vX.Y.Z -g
```

`-g` installs for your user instead of the current project. The command asks
which clients to set up; name them instead with `-a`, for example
`-a claude-code -a codex -a github-copilot`, and add `-y` to skip its prompts.
A global install puts the kit in `~/.agents/skills/`, which Codex and Copilot
CLI read, and links to it from Claude Code's `~/.claude/skills/`; add `--copy` to
copy instead, for example where symlinks are unavailable. To use the Copilot
harness in VS Code, also link the kit into its documented personal skills folder:

```sh
mkdir -p ~/.copilot/skills && ln -s ~/.agents/skills/ai-guidance-toolkit ~/.copilot/skills/ai-guidance-toolkit
```

or copy the folder there where symlinks are unavailable. The version after
`skills@` pins the installer itself.

**With git.**

1. Clone the repository outside any target repository and check out a release
   tag:

   ```sh
   git clone https://github.com/Haybash/ai-guidance-toolkit.git ~/src/ai-guidance-toolkit
   git -C ~/src/ai-guidance-toolkit checkout vX.Y.Z
   ```

   Any location works; `~/src` is an example. A branch or a modified clone is
   unreleased and suits only labeled previews. Releases before 2.0.0 use a
   different layout; follow the README of the release you install.

2. Link the clone's skill folder into the personal skills folder of each client
   you use:

   | Client | Personal skills folder |
   | --- | --- |
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.agents/skills/` |
   | Copilot CLI | `~/.copilot/skills/` or `~/.agents/skills/` |
   | VS Code (Copilot harness) | `~/.copilot/skills/` |

   ```sh
   mkdir -p ~/.claude/skills ~/.agents/skills ~/.copilot/skills
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.claude/skills/ai-guidance-toolkit
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.agents/skills/ai-guidance-toolkit
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.copilot/skills/ai-guidance-toolkit
   ```

   These three links cover Claude Code, Codex, Copilot CLI and the Copilot harness
   in VS Code. For another client, check its documentation for a personal skills folder; if it
   has none, use the [paste method](#run-without-skill-support).

Then start a new session and confirm the skill is listed: type `/` in Claude
Code or VS Code, or use `/skills` in Codex.

The skill is meant to run only when you call it. Claude Code, Copilot CLI,
the Copilot harness in VS Code and Grok Build Agents Window document
`disable-model-invocation` in SKILL.md. Codex uses
[agents/openai.yaml](agents/openai.yaml) to disable implicit invocation.
Other clients that read `~/.agents/skills/` may choose the skill based on its
description. Check your client version and decline any start you did not request.

Install notes:

- Without Node.js or git, download the release tag's source archive, then copy
  its `skills/ai-guidance-toolkit` folder into each client's personal skills
  folder. Runs verify that copy against CHECKSUMS too.
- A shallow clone of the tag works: updates read earlier rule texts from the
  release's [rule-history.md](rule-history.md), not from older tags.
- On Windows, creating symlinks needs Developer Mode or administrator rights;
  without them, use `--copy` or copy the skill folder into each client's skills
  folder.
- The `skills` command sends anonymous usage telemetry unless
  `DISABLE_TELEMETRY=1` is set.
- Claude Code may ask permission for the hashing or git commands the skill runs
  in the kit folder. If none can run, the run is labeled unverified.

**Update:** read the new release's [changelog](CHANGELOG.md) entry and install
its tag the same way: `npx skills@1.7.4 add Haybash/ai-guidance-toolkit#vX.Y.Z -g`
again, or `git -C ~/src/ai-guidance-toolkit fetch --tags` and check out the new
tag. Then run the skill in each target repository. The run first works out
whether it is [an update](#updates-and-version-tracking). Installing a release
changes no target repository by itself. **Remove:** uninstall with the same tool
(`npx skills@1.7.4 remove ai-guidance-toolkit -g`) and remove any VS Code link
you added. For a linked git clone, remove the links you created.

## Run without skill support

For a client without skill support, paste the entire [bootstrap](bootstrap.md),
or attach it and explicitly ask the agent to read the whole file and perform the
workflow. A bare attachment or link is not assurance that the agent used it.

### Sample deployment prompt

Give the agent access to both folders, replace the two location placeholders and
paste this. The kit's source folder is the skill folder,
`skills/ai-guidance-toolkit` in a clone or download:

```text
Use AI Guidance Toolkit on a target repository.

Guidance-kit source folder: <GUIDANCE_KIT_ROOT>
Deployment target repository: <TARGET_REPOSITORY_ROOT>
MODE=propose
REMEDIATION=off

Read SKILL.md in the source folder in full and follow it, with the source folder
as the kit folder and the deployment target as the target. Keep the two separate.
```

SKILL.md then directs the run exactly as the installed skill would: which kit
files to read, how to resolve their links and how to verify the release. The
prompt names no release on purpose: the kit folder's verified release decides
it, and the run reports and pins that release and its CHECKSUMS digest, with the
tag and commit for a clone. These labels supply locations for this run only;
they do not configure a client, register a command or grant file permissions.

### When the kit folder is inaccessible

An agent can read only the locations its client allows; a folder an IDE can
open may be out of reach for a CLI sandbox or cloud agent. Then attach the files
instead, and say which kit they come from. Copying only the bootstrap into the
target breaks its links to the other kit files.

| Task | Files to attach |
| --- | --- |
| Untracked proposal | The bootstrap; no verified release or adoption claim |
| Tracked setup | The complete released skill folder, including CHECKSUMS, with relative paths intact. Supply the CHECKSUMS digest from a trusted source such as the release tag message. Read the rule history index. |
| Selective update | Supply the same complete folder and trusted digest as for tracked setup. Read the full rule history. |
| Adherence audit or plan | The remediation workflow, approved rules and supporting decisions. Include verified sources and tracking records for [delivery checks](remediation.md#stage-a--establish-an-auditable-baseline) where applicable |

If the client can read only selected files or cannot verify the release,
report that limit. For setup or updates, offer only an unverified preview
and leave adoption records unchanged. Nothing is extracted into the target or
installed. Attaching the remediation workflow does not opt into it; its default
remains off.

## Mode and remediation combinations

A quick reference for choosing settings. The
[bootstrap inputs](bootstrap.md#optional-inputs) and the
[remediation invocation](remediation.md#invocation-and-authority) own the
definitions. Two independent settings apply:

| Setting | Options | Default | Controls |
| --- | --- | --- | --- |
| `MODE` | audit, propose, apply | propose | Only apply writes authorized guidance, navigation and records. Audit and propose never write files |
| `REMEDIATION` | off, audit, plan | off from the bootstrap; audit when remediation is run directly | Read-only assessment against **approved** rules. Only apply or a standalone assessment permits a separately approved record save |

Remediation assesses only approved rules. With `MODE=audit` or `propose`, nothing
new is approved in that run, so on a repository without approved rules Phase 6
returns the required decisions instead of findings. With `MODE=apply`, guidance
applied and validated in that run counts as approved for the assessment, and the
findings say they rest on guidance not yet human-reviewed.

### Review one proposal

The [proposal](bootstrap.md#one-proposal-and-approval) shows conflicts first.
Compare both wordings, their owners and the effect of each recommendation.
Accept all recommendations together, review conflicts or individual rules,
override, defer or cancel. Review alone approves nothing. Deferred items and
dependent records stay untouched. Cancellation writes nothing.

Direct apply can cover unambiguous guidance edits within the request. See
the proposal before any edits. If a choice needs approval, all edits wait.
Explicitly cover moves, material policy changes, unexplained differences
and replacements with their reasons. A single reply can cover them all.
Relaxing stronger policy needs a specific authorized override naming the
protection and reason. Apply grants no authority for new tools, application
refactoring, CI changes or publishing.

### Bootstrap combinations

| # | MODE | REMEDIATION | Result | Typical use |
| --- | --- | --- | --- | --- |
| 1 | audit | off | Report current guidance state | What guidance exists? |
| 2 | audit | audit | Report guidance; assess code against existing approved rules | Health check of an already-governed repository |
| 3 | audit | plan | As 2, plus ranked remediation batches | Read-only review of an already-governed repository |
| 4 | propose | off | Report and design guidance changes; no edits | Normal first step (both defaults) |
| 5 | propose | audit | Propose changes; assess code against existing approved rules; proposals stay pending | Revise rules while seeing current adherence |
| 6 | propose | plan | As 5, plus ranked remediation batches | As 5, with a plan |
| 7 | apply | off | Write approved guidance only (and, for verified tracked adoption, the lock file and ledger) | Normal second step after approving 4 |
| 8 | apply | audit | Write guidance, then assess code against the newly approved rules | Setup and adherence check in one run |
| 9 | apply | plan | As 8, plus ranked remediation batches | Most complete single run |

No combination edits application code, runs project tests or authorizes
implementation. Fixing code is always a separate, explicitly approved request.

### Direct remediation (approved rules already exist)

| # | Invocation | REMEDIATION | Result |
| --- | --- | --- | --- |
| 10 | remediation workflow | audit (default; need not be stated) | Per-rule findings, coverage, gaps/unknowns and candidate responses |
| 11 | remediation workflow | plan (must be stated) | As 10, plus ranked, dependency-aware batches |

### Example prompts

With the skill, put the settings after the command, for example
`/ai-guidance-toolkit MODE=apply REMEDIATION=plan`. Without it, start from the
[sample deployment prompt](#sample-deployment-prompt) and change only its `MODE`
and `REMEDIATION` lines. The fragments below are shorthand for those settings,
not replacements for the source-verification steps.

| # | Setting lines or request |
| --- | --- |
| 1 | `MODE=audit` and `REMEDIATION=off` |
| 4 | `MODE=propose` and `REMEDIATION=off` (the sample as written) |
| 7 | After reviewing 4 in the same conversation: "Approved, apply the proposal." |
| 9 | `MODE=apply` and `REMEDIATION=plan` |
| 10 | "Run the AI Guidance Toolkit remediation workflow on \<TARGET_REPOSITORY_ROOT\> using its approved rules." |
| 11 | As 10, adding `REMEDIATION=plan` |

The skill finds [remediation.md](remediation.md) in its own folder. Without the
skill, make it accessible or attach it for 2, 3, 5, 6, 8, 9, 10 and 11; a link
alone does not load it.

### Common paths

- **New repository, step by step:** 4 → approve → 7 → 10 or 11.
- **New repository, one run:** 9.
- **Existing approved rules, code check only:** 10 or 11.
- **New toolkit release:** 4 with the requested `SOURCE_RELEASE` → approve → 7,
  following the [versioning workflow](versioning.md#reconciliation-procedure);
  optionally 10 afterwards.

## Updates and version tracking

[release.json](release.json) owns the kit release and the per-rule and component
revisions; [versioning.md](versioning.md) owns the revision conventions, release
verification, the target lock file and ledger, and reconciliation; the
[changelog](CHANGELOG.md) owns the release history. **1.0.0 was the first
production release.** Production is the maintainer's release designation, not
evidence of target adoption, client loading or application adherence; this
repository does not record target deployments.

Tracked deployments keep `ai-guidance.lock.json` and `ledger.md` together in
`.agent-rules/ai-guidance/`. The lock lists reviewed owners and revisions.
The ledger explains approvals and exceptions. Neither needs a read line.

Each setup or update first works out [which path applies](bootstrap.md#first-setup-or-update).

| Your repository has | What the run does |
| --- | --- |
| No sign of the toolkit, with or without its own instructions | A first setup. It compares your instructions with the rules and proposes what to keep, add or move |
| A complete lock file and ledger from release 2.14.0 or later | An update. It proposes only what changed |
| Records from a release before 2.14.0 | Stops without changing anything. Install release 2.18.0, the last one that can convert those rules, and finish that first. Then update to the newer release |
| Missing, incomplete, unreadable or competing records | Stops without changing anything and asks. It never starts over on its own |

Where you already have instructions, compare them with the source rule. Look for
omissions and extra restrictions, even when a recorded digest matches. Copy each selected rule verbatim with its
ID and heading. Keep stronger requirements and compatible additions separate.
Where an approved replacement applies, deliver only that instruction and
record its scope and reason. Put critical variations in root `AGENTS.md`.

For each proposed move, review the source, destination,
scope and what stays behind. Approve each move explicitly, even in apply
mode. A move alone preserves local wording, exceptions, unrelated sections,
assessment history and source revisions. A declined move, disputed owner or failed or unavailable
required check leaves the affected source and prior adoption intact. Check
the new layout in a disposable checkout before retiring old delivery paths.

[Verify each rule](versioning.md#verify-each-rule), including those sharing
one section, and check the read instructions before updating records.
Unverified wording blocks affected updates. An unchanged rerun writes nothing.

For a later update, install the requested release and run the skill in the
target, beginning in propose mode. Like a package manager's outdated check, the
run first reports, per rule, the revision in the target's lock file against the
one in the new release, and whether local guidance changed since its review. It
then proposes only relevant changes and preserves local variations; the lock
file advances only for rules actually reconciled. Partial adoption is supported
and stated explicitly. No updater, recurring automation or new application gate
is installed.

## Adherence audit and remediation

After rules are approved, opt into the
[adherence and remediation workflow](remediation.md) with `REMEDIATION=audit` or
`plan`. It assesses existing code and process evidence against the approved
rules, including additions and applicable replacements. Report delivery
mismatches separately from code findings. Unexplained edits cannot change
the audit baseline. Keep prior assessments and finding IDs when reassessing
affected rules.

| Selection | Result | Authority |
| --- | --- | --- |
| `REMEDIATION=off` | Existing guidance-setup behavior; default | No adherence audit or application remediation |
| `REMEDIATION=audit` | Per-rule/clause assessment, inspection scope, evidence, gaps/unknowns and candidate responses | Read-only, with the record exception below. No project-code or test execution |
| `REMEDIATION=plan` | Audit plus prioritized candidates, separate risk/value analysis, rule-impact summary and bounded implementation batches | Read-only; a plan does not authorize implementation |
| Later explicit batch approval | Smallest approved implementation and validation under the separate execution contract | Only the named reviewed plan; no automatic next batch or broad cleanup |

For an already-governed repository, invoke the workflow directly with approved
rule sources and target scope; there is no need to regenerate guidance. If only
draft rules exist, obtain approval first. Reports stay in the conversation
in bootstrap audit and propose modes. During apply or a standalone assessment
you can separately approve saving a compact
[assessment record](remediation.md#assessment-record). Reuse its existing
owner or, for a new record, use a separate section in `ledger.md` where
available. The workflow owns how evidence is
weighed, how plans are ranked and the safeguards for a later approved execution.

### Worked guidance repairs

These examples follow the workflow's
[index](remediation.md#assess-the-repository-index-and-readme-navigation) and
[guidance](remediation.md#assess-guidance-ownership-and-project-memory) checks.
In each one, the audit and plan change no files. A named approval then covers a
repair under the [repair rules](remediation.md#approved-guidance-repairs). Finding
IDs are per project.

#### Create a missing index

The [small Python command](#small-python-command) has approved R14, R15, R16 and
R21, but no `docs/REPO_INDEX.md` and no link to one. Its `AGENTS.md` has this
paragraph.

```markdown
## Where things are

`tool.py` is the command and `tests/` has its tests. `scripts/` builds the report from the template in `assets/`. `docs/` has the usage guide. `build/` is generated: never edit it by hand, and run `scripts/build_report.py` before committing a template change.
```

| | F-001 · Missing index | F-002 · Mixed passage |
| --- | --- | --- |
| Evidence | No file at any path covers the directories by purpose. Neither entry point links to one | The paragraph lists locations and ends with a rule about `build/` |
| Affected paths | `docs/REPO_INDEX.md` (new), `README.md`, `AGENTS.md` | `AGENTS.md` |
| Proposed owner | `docs/REPO_INDEX.md` | The index for locations. Root `AGENTS.md` for the rule |
| Risk | Low. A wrong row misdirects readers. Without an index, the list in `AGENTS.md` keeps growing | Moderate. The rule could leave with the locations |
| Approval | Create the index and add both links | Replace the paragraph. Needs F-001 first |
| Recheck | Follow both links, resolve every row and compare the rows with the tree | Find the whole rule in `AGENTS.md` and each location in the index |

The user replies, “Create the index with both links (F-001) and split the
paragraph (F-002).” The repair creates the [small project index](#small-project-index)
and adds its link to `README.md`. The paragraph in `AGENTS.md` becomes two parts.

```markdown
## Repository navigation

To find a directory, see the [repository index](docs/REPO_INDEX.md).

## Working rules

- `build/` is generated: never edit it by hand, and run `scripts/build_report.py` before committing a template change.
```

If the project already has a Working rules section, the rule joins it. With
approval for F-001 only, the paragraph stays as it was.

#### Repair an existing index

The [multi-component project](#multi-component-project-index) keeps its index at
`docs/code-map.md`. A line under the table reads, “Formats means export formats
here, not page layout.” The audit finds four separate problems.

| | F-001 · Unlinked | F-002 · Stale path | F-003 · Broken link | F-004 · Conflict |
| --- | --- | --- | --- | --- |
| Evidence | `README.md` links to `docs/code-map.md`. `AGENTS.md` does not | The row for `packages/web/src/features/find/` names a directory that was renamed to `search/` | The `schemas/` row shows the right path but links to `schemas/`, which resolves to `docs/schemas/` | `AGENTS.md` says never to edit the generated client. `docs/contributing.md` says to patch it by hand for urgent fixes. The index row for the client says “Do not edit.” None of them names an owner |
| Affected paths | `AGENTS.md` | `docs/code-map.md` | `docs/code-map.md` | `AGENTS.md`, `docs/contributing.md`, `docs/code-map.md` |
| Proposed owner | `docs/code-map.md`, the existing index | The same index | The same index | Undecided |
| Risk | Low. A second index would compete with this one | Low. Confirm the new path before editing | Low. The target changes, not the description | High. Either choice drops an instruction someone may rely on |
| Approval | Add one link | Correct the path and link in one row | Correct one link target | A decision on which instruction governs, then approval to edit every text that disagrees with it |
| Recheck | Both entry points reach the same file | The row matches the tree | The link resolves from `docs/` | All three files give the chosen instruction, with its conditions |

The user approves F-001 to F-003 and leaves F-004 open. The repair adds the link
and corrects two rows. The file keeps its name, its other rows and the line about
formats. All three texts in the conflict stay, and F-004 stays open under its ID.

A second audit reports only F-004. After the user settles it and that edit is
made, an audit proposes nothing. If someone later moves `tools/` and updates its
rows [in the same change](#reuse-and-update-an-index), the next audit still
proposes nothing. If they forget the rows, it reports a stale path.

#### Fix duplicate, misplaced and obsolete guidance

Suppose a later audit of the same project finds four other problems, F-005 to
F-008. Each needs its own approval.

| Finding | Evidence to show | Proposed repair |
| --- | --- | --- |
| F-005 · Duplicate: `README.md` repeats the full setup steps from `docs/contributing.md` | Both texts side by side, with anything only one of them says | Keep the owner's steps. Replace the copy with a short summary and link. Bring any extra requirement to the owner first |
| F-006 · Misplaced: root `AGENTS.md` says “In `packages/web/`, keep basket totals in integer cents.” | The rule covers one folder and is not needed on every task | Move the whole rule to `packages/web/AGENTS.md` (new) and add its “must read” line to the root. Include `packages/web/CLAUDE.md` only for [verified imports](#when-a-client-file-is-needed) |
| F-007 · Obsolete: a contributing section describes how to help finish the XML exporter | The exporter shipped, and nothing links to the section. It also says “Run the schema check before changing an exporter.” | Remove the finished steps. Keep the schema check in the contributing guide, because it still applies |
| F-008 · Broken reference: `docs/ARCHITECTURE.md` links to `docs/setup.md` | That file is gone. Its text is now under Setup in `docs/contributing.md` | Point the link there. If no replacement existed, report it and ask instead of creating an empty guide |

The shared risk is losing a requirement that only the old text holds. To recheck,
compare every requirement with the result and follow each changed link and
required read.

Length alone is not a finding. Check the approved delivery plan. Keep
safeguards that must be visible before a read in the root. Put other
every-task rules in the [mandatory core](#always-on-and-on-demand).

#### Review project memory

A project already keeps `docs/agent-notes.md`. These lines in root `AGENTS.md`
lead to it and to the export rules.

```markdown
- Before changing export code, you must read `docs/agent-notes.md`.
- Before editing or reviewing any file under `packages/export/`, you must read `packages/export/AGENTS.md`.
```

`packages/export/AGENTS.md` says, “Keep CSV export streaming. Loading a whole
file runs out of memory on the smallest supported server.” The audit compares
each note with that rule, the code and the project's settings.

| ID | Entry in the notes | Evidence | Proposal |
| --- | --- | --- | --- |
| F-001 | “CSV export loads the whole file, so split anything over 10 MB first.” | Stale. The export now streams, and the current rule requires it | Remove |
| F-002 | “Keep CSV export streaming. Loading a whole file runs out of memory on the smallest supported server.” | Duplicate. It repeats its owner in full, and the owner has its own required read | Remove |
| F-003 | “Keep `xmlkit` below 3 until 3.1 fixes namespaces. Owner: export team.” | Expired. The project requires `xmlkit` 3.1 or later, and its namespace test runs in the existing checks | Remove |
| None | “Never run two exports into one output folder. The second run deletes the first one's files.” | Still required. The code still clears the folder, and no other file has the warning | Keep |
| None | “Keep the v1 JSON field names until the partner API drops them. Owner: API team.” | Active exception. The partner API still uses them | Keep |

For F-001 to F-003 the affected path is `docs/agent-notes.md`. The owner of
export rules stays `packages/export/AGENTS.md`. The risk is losing a condition
that only the notes hold, so compare each entry with its owner first. The
approval names each entry to remove. To recheck, read the remaining notes against
current policy and follow both required reads.

After the user approves removing those three entries, the notes hold the warning
and the exception. Both “must read” lines and the export rule are unchanged. A
second review proposes nothing. The project gains no new memory file, entry limit
or automatic cleanup. If the evidence for one entry is missing, for example
because nobody can tell which `xmlkit` version is in use, keep it and ask.

## What a run generates in a target

Every adoption uses the [shared layout](bootstrap.md#shared-repository-rules).
Contributor procedures stay with their owners, linked from existing navigation.
The report and coverage table normally stay in the conversation.

| Location | What belongs there |
| --- | --- |
| Root `AGENTS.md` | Selected clients and modes, short orientation, critical safeguards in full and explicit reads |
| `.agent-rules/core.md` | Complete shared rules agents must read before every task |
| `.agent-rules/<topic>.md` | One copy of each topic that spans folders, such as Python or tests |
| `<folder>/AGENTS.md` | Rules for that folder only, where needed |
| `.agent-rules/ai-guidance/maintenance.md` | How to change guidance. Only this file in the [records directory](#updates-and-version-tracking) gets a read line |
| Client files | None by default. Client-only instructions and [imports a client needs](#when-a-client-file-is-needed), each with a recorded reason. No copies or symlinks to shared rules in client rules folders |

The bootstrap lists the [root sections and topic owners](bootstrap.md#root-sections-and-topic-owners).
See [worked cleanups](#clean-up-root-agentsmd) of two real files.

A run links to an existing [repository index](#repository-index). If there is
none, the proposal includes one as a follow-up. Accepting all recommendations
does not create it. Name it in your reply if you want it.

### Always-on and on-demand

The root is the entry point. Keep local safety limits and approvals visible
even if the next read fails. Put the full shared rules for every task in
`.agent-rules/core.md`. Near the top of root `AGENTS.md`, use this heading
and both opening paragraphs exactly, before links to guidance.

```markdown
## Required on every task

A link never proves that a file loaded. Open it. Read adjoining files, callers and the documents that refer to the change.

Before every task, you must read `.agent-rules/core.md` in full.
Do this before planning, investigation, edits or review, even for a question or a one-line change.
Resolve all paths from the repository root. Read consecutive ranges if a view is cut short.
Open every matching topic below too. Stop and report any missing or unreadable required file.

Guardrails from [the core](.agent-rules/core.md) apply immediately. Stay within approved scope. Never weaken tests to make a run pass. Keep secrets private. Verify command effects and get the required authorization before destructive actions.
```

Keep each opening paragraph on one line. Keep the R02, R10 and R12
reminders visible alongside any stronger local safeguards. Check reminders
against their approved owners. They never replace the complete rules.
The separate file keeps the entry point short. It still costs a read on
every task. A client that discovers the root may skip the file. Verify a
complete read before work in each selected mode, from the root and a nested
folder. Check even a read-only question. A prompted read proves only that
prompted route. Keep the old delivery and records if a
[required check](bootstrap.md#live-checks-and-records) fails or cannot run. A
missing read is a delivery gap.

Use the [deployment categories](bootstrap.md#deployment-categories) to choose
one owner per rule and label each scoped read. A README review needs the core
and documentation. A Python test change needs the core, code and testing.
A manifest-only review still needs dependency guidance. Combine all matches,
including local requirements. Optional task detail cannot replace these reads.
Keep the kit, adoption lock and ledger out of ordinary working context.

For an existing adoption, compare the approved owners and the new category
plan. Propose each move, preserve stricter local requirements and get approval
before changing files. Check the actual triggers before proposing a rename.
Reconcile changed R14 and R16 as rule updates. A path-only move of an unchanged
rule preserves its source identity. Never deploy from an unreleased branch.

### Agent selection and evidence

The historical client checks below predate the separate core file. They do
not verify that clients open it before work.

Claude Code, Codex and Copilot (CLI and VS Code) are the supported and tested
clients. No other client has been tested, whether or not it reads `AGENTS.md`.
In the manually migrated utility-skills pilot, each opened the Python rules
before a Python edit and left them alone on a README edit. One run per case
does not establish reliability, automatic loading, adherence, nested discovery
or migration by the toolkit.

Separate checks on 2026-12-30 used fresh sessions at the roots of synthetic
repositories. Claude Code 2.1.358, Codex CLI 0.180.0, Copilot CLI 1.0.129
and Copilot in VS Code 1.143.0 (Edit mode with the integrated Copilot CLI
provider and the target attached) each completed three edits. Each read the
Python rule before editing Python and `api/AGENTS.md` before editing a file
under `api/`. Both edits included the marker required by the matching rule.
No scoped rule read appeared in the README-only trials.

The root instructions appeared before the first tool call in Claude Code
and both Copilot clients. Automatic root inclusion in Codex and automatic
inclusion of scoped rule text in any client remain unverified. These checks
did not isolate the effect of the read lines or test launches inside `api/`.

On 2027-01-01, fresh headless Claude Code 2.1.358 sessions in synthetic
repositories reproduced a difference first seen on 2026-12-31. Each folder
had an `AGENTS.md`. The import variant added a sibling `CLAUDE.md` containing
only `@AGENTS.md`. The table shows the shared files in `/context all` at
startup, one run per cell.

| Launch folder | Native | With imports |
| --- | --- | --- |
| Root | Root `AGENTS.md` | Root `AGENTS.md` |
| `api/` | Root and `api/AGENTS.md` | Only `api/AGENTS.md`, even though both `CLAUDE.md` files appeared |

In a control with one run per launch folder, the root `CLAUDE.md` also imported two ordinary
files. Both appeared from the root. From `api/`, only the one inside `api/`
appeared. This matches Claude Code's [external import boundary](https://code.claude.com/docs/en/memory#import-additional-files).
The runs did not establish the approval state or test interactive sessions,
an adopting repository or adherence. Verify each workflow separately.

**To add a client**, rerun in propose mode with the updated `TARGET_AGENTS`.
Check the version, mode, launch folder and discovery settings against
[Phase 3](bootstrap.md#phase-3--select-delivery-for-the-actual-agents).
Review the root list and any [client file it needs](#when-a-client-file-is-needed)
before applying. Avoid a Copilot stub solely for the root. Leave personal and
managed settings alone.

Start fresh sessions for matching, unrelated and nested work. Check tool logs
for reads before work and client diagnostics for automatic inclusion. Record
each separately from what the agent actually did. A reply alone proves none
of these. Leave unavailable checks unverified.

Other clients vary. OpenCode discovers `AGENTS.md` automatically along its
workspace path. [OpenCode instruction discovery](https://opencode.ai/docs/instructions/#scope)

Existing Gemini CLI installs can include `AGENTS.md` by setting
`context.fileName`. [Gemini CLI context filename](https://geminicli.com/docs/cli/gemini-md/#customize-the-context-file-name)

### When a client file is needed

Root `AGENTS.md` is the only shared entry point by default. Selecting a client
does not call for a file of its own. [Phase 3](bootstrap.md#phase-3--select-delivery-for-the-actual-agents)
owns the choice and the
[conditions for Claude Code](bootstrap.md#native-discovery-or-an-import-for-claude-code).

| Situation | Client files | `claude` in the [layout check](#getting-rules-read-and-followed) |
| --- | --- | --- |
| Fresh sessions confirm native discovery in every selected mode and launch folder | None. Client-only rules can stay in `.claude/rules/` | `"native"` |
| A workflow needs imports and fresh sessions confirm the required shared files from every selected launch folder and mode | One `@AGENTS.md` import beside the root and every nested `AGENTS.md` | `True` |
| Neither route is verified throughout, including when a nested launch misses the root | Keep existing files. Add none. Give each one that stays the [read line](bootstrap.md#when-a-client-file-stays), and report the gap | `True`. A pass checks structure only. With no imports, report `missing import` or `broken import` as an open question |
| Claude Code is not selected | None for Claude Code | `False` |

A root `CLAUDE.md` added for one workflow also stops default native discovery
for the others. Check them all. Record each exception on one line beside
the client list in root `AGENTS.md`. Name the client and mode, the affected
workflow, the reason and how it was verified. For example:

```markdown
## Project overview

Selected clients: Claude Code CLI, Codex CLI, Copilot CLI.

- Claude Code CLI 2.1.270 (headless) needs `CLAUDE.md` because native discovery starts at 2.1.277. This checkout runs only release checks from the root. Verified root `AGENTS.md` in `/context all` on 2026-12-31. Review after upgrade.
```

That record is made up for this example.

### Migrate from client-specific files

This is a [first setup](bootstrap.md#first-setup-or-update) of a made-up project
that already has client files and no toolkit records. It selects Claude Code CLI,
Codex CLI and Copilot CLI. It has no `AGENTS.md`, so Codex gets no project
guidance at all.

| Source | Loads for | Text |
| --- | --- | --- |
| `CLAUDE.md` | Every Claude task | “Never commit customer data.” |
| `CLAUDE.md` | Every Claude task | “Before changing a file in `db/migrations/`, get approval from the data team. Comment-only edits are exempt.” |
| `CLAUDE.md` | Every Claude task | “Use plan mode for changes under `src/billing/`.” |
| `.claude/rules/python.md` | `paths: src/**/*.py` | “Keep public functions typed. Leave `src/generated/` alone.” |
| `.claude/rules/tests.md` | `paths: tests/**` | “Mock the database in tests.” |
| `.github/copilot-instructions.md` | Every Copilot task | “Never commit customer data.” |
| `.github/instructions/web.instructions.md` | `applyTo: web/**` | “Keep prices in integer cents.” |
| `.github/instructions/tests.instructions.md` | `applyTo: tests/**` | “Use a real SQLite database in tests.” |

The proposal gives each line one outcome and writes nothing.

| Text | Proposed outcome |
| --- | --- |
| Approved every-task catalog rules | Copy the complete approved bodies from the verified release into `.agent-rules/core.md`. Keep the required read and safety reminders in the root |
| Customer data, in two files | A duplicate. One copy in root `AGENTS.md`, because it must never be broken |
| Migrations | Root `AGENTS.md`, word for word, with its trigger, approval and exemption |
| Plan mode | Client-only. It stays with Claude Code |
| Python | `.agent-rules/python.md`, with the exclusion. The “must read” line covers Python files under `src/` only |
| Web prices | `web/AGENTS.md`, with a “must read” line for `web/` |
| The two test rules | A conflict. Both stay where they are until someone decides |

Codex now gets rules that only the other clients had. The proposal says so,
because the user may have meant a rule for one client only. GitHub lists
`CLAUDE.md` and `.claude/rules/` for Copilot CLI too, so check what it already
loads before calling a rule Claude-only.

After approval, and with native discovery verified, root `AGENTS.md` holds:

```markdown
## Project overview

Selected clients: Claude Code CLI, Codex CLI, Copilot CLI.

- Claude Code CLI (interactive) keeps `.claude/rules/billing.md`, because plan mode is specific to it. Affects work under `src/billing/`. Loading verified with `/context all` on 2026-12-31.
- Claude Code CLI (interactive) keeps `.claude/rules/tests.md` and Copilot CLI (interactive) keeps `.github/instructions/tests.instructions.md`, because the two disagree. Affects test changes. Copilot CLI can load both. Each verified in a new session on 2026-12-31. Remove once the maintainers choose one rule.

## Required on every task

A link never proves that a file loaded. Open it. Read adjoining files, callers and the documents that refer to the change.

Before every task, you must read `.agent-rules/core.md` in full.
Do this before planning, investigation, edits or review, even for a question or a one-line change.
Resolve all paths from the repository root. Read consecutive ranges if a view is cut short.
Open every matching topic below too. Stop and report any missing or unreadable required file.

Guardrails from [the core](.agent-rules/core.md) apply immediately. Stay within approved scope. Never weaken tests to make a run pass. Keep secrets private. Verify command effects and get the required authorization before destructive actions.

## Working rules

- Never commit customer data.

## Approval boundaries

- Before changing a file in `db/migrations/`, get approval from the data team. Comment-only edits are exempt.

## File-specific guidance

- **Guidance maintenance** — Before editing or reviewing any agent guidance, including skills, nested instructions, client pointers, project memory files and files under `.agent-rules/`, you must read `.agent-rules/ai-guidance/maintenance.md`.
- **Code and contracts** — Before editing or reviewing any Python file under `src/`, you must read `.agent-rules/python.md`, even for a one-line change.
- **Web** — Before editing or reviewing any file under `web/`, you must read `web/AGENTS.md`.
```

Test the proposed layout without the old routes in an authorized disposable
copy. For each selected client and mode, start fresh sessions at the root
and in `web/`. Check the customer data rule at startup in both places, the
Claude plan mode instruction in both Claude launches and the prices rule
on a `web/` launch. From each location, try a web change and a separate
root README edit where permitted. Verify the full core read before either
task. Check for the web rule before web work and the documentation rule
if adopted before the README edit. The web rule is unnecessary on a
root-only README edit. Leave blocked checks open.
Record startup inclusion, tool reads and what the agent did separately.

- **Native discovery works in every selected mode and launch folder.**
  The plan mode line moves word for word to `.claude/rules/billing.md`.
  It has no `paths`, so it still loads for every task. The user approves
  removing `CLAUDE.md`, and the layout check uses `claude="native"`.
- **Imports are needed and verified in both locations.** `CLAUDE.md` becomes
  `@AGENTS.md` followed by the plan mode line. `web/CLAUDE.md` holds only
  `@AGENTS.md`. The client list replaces the billing file entry with the
  exception below. The check uses `claude=True`.

  > Claude Code CLI 2.1.358 (interactive only) keeps `CLAUDE.md` for plan mode under `src/billing/`, so `CLAUDE.md` and `web/CLAUDE.md` import their shared files. Affects all Claude tasks in this checkout. With external imports approved, `/context all` showed both root files from both folders and both web files from `web/` on 2026-12-31.

- **Checks fail or cannot run.** For example, a correct prices edit cannot
  make up for a missing root rule on a web launch. Nothing leaves the client
  files. The moves stay open and name the missing check. With approval, the new
  shared files are still added and recorded. The originals stay as matching
  copies until the moves are verified. `CLAUDE.md` gets the
  [read line](bootstrap.md#when-a-client-file-stays) for `AGENTS.md`. Loading
  stays unverified. Attach the rules to any session that does not load them, and
  say so in the report.

Retire a source only after fresh sessions without it get the same rules in
every selected client, mode and launch folder where they apply, and the user
approves each removal. This includes `CLAUDE.md`. The two test files stay.

Other starting points need the same care.

| You find | Do this |
| --- | --- |
| `web/AGENTS.override.md` says “Keep prices as decimals” | Codex reads it instead of `web/AGENTS.md`, so the two conflict. Leave the web rule in its old file and ask |
| The same rule covers `src/**` for one client and every Python file for another | Show both scopes. Do not widen or narrow either one without a decision |
| `.claude/CLAUDE.md` and `CLAUDE.md` both import `AGENTS.md` | Duplicate delivery. Propose keeping the one beside `AGENTS.md` |
| Copilot CLI is selected with Claude Code files | GitHub lists `AGENTS.md`, `CLAUDE.md` and `.claude/rules/` for Copilot CLI. Check whether text arrives twice or a Claude-only rule reaches it, and record the result |
| Copilot Chat on GitHub.com is selected | GitHub does not list `AGENTS.md` for it. Keep `.github/copilot-instructions.md` and record the exception |
| A path filter that a “must read” line cannot express | Keep the client rule and leave that move unresolved |

### Choose verification before applying changes

The [verification plan](bootstrap.md#plan-guidance-verification) is part of
setup and updates. Ask to see the affected tasks and expected reads before
authorizing model use. The installed skill can plan from the proposed changes
without a test runner. It does not install tests, schedule jobs or change CI.

For example, suppose one Python file owns both coding and dependency rules.
Changing those rules calls for a code review, a manifest review and a
nested test review that also checks testing guidance. Add a root question
and an unrelated nested edit. With two CLI clients and one launch location
per task, that is five tasks per client, ten initial sessions. Each session
can make multiple requests. Check the account plan for cost. Approve only
the clients, services, data, edits and retries you intend to use.

Recommend offline CI checks when guidance, its owners, records or checks
change. Include renames and deletions. Keep the checker and expectations
on a trusted revision. If an update changes the expected layout, review
the new expectations independently. Run locally where CI is unavailable.
Keep model calls out of CI. After offline checks pass, use approved,
disposable sessions before retiring old routes or updating records. Without
them, additions can still be recorded, but [moves wait](bootstrap.md#live-checks-and-records).
Report missing evidence and any prompted retries separately.

If you already have a trusted toolkit checkout, its optional
`tests/guidance/README.md` explains the offline planner and live commands.
The installed skill omits that directory. Check uncovered tasks manually,
including client startup and editor behavior.

### Getting rules read and followed

Under `## File-specific guidance` in root `AGENTS.md`, give every scoped topic,
maintenance file and nested `AGENTS.md` its own line. For example,

> **Code and contracts** — Before designing, editing or reviewing Python code, interfaces or data contracts, even before choosing files, you must read `.agent-rules/python.md`, even for a one-line change.

For [R22](bootstrap.md#r22--adding-and-retiring-features), propose the complete
rule in `.agent-rules/features.md` and this line in root `AGENTS.md`:

> **Features** — Before planning, designing, implementing, retiring or reviewing a feature, option or parallel workflow, you must read `.agent-rules/features.md`, even before choosing files.

Check that both planning a second configuration flag and reviewing its
replacement at completion require the read. Correcting a README typo alone
does not. An optional skill cannot replace this instruction.

Name the action, matching task or files and exact path. Avoid “when relevant” or
“unless already loaded”. All matching instructions apply. Moving rules out
of client folders gives up automatic path matching there. Reserve “must” for
required reads and critical rules. Emphasis alone offers no guarantee.

Use the [Phase 5 checks](bootstrap.md#phase-5--validate-and-hand-off) to
catch broken instructions and stale records. The optional
[Python example](scripts/layout.py) takes an inventory of guidance text,
including client rules and tracked owners. Its examples run from the kit
folder with `python3 -I -B -m doctest scripts/layout.py`. Review it first.
This command tests synthetic examples only. For a real check, use a reviewed
JSON object with repository-relative paths as keys, text as values and
`null` for links. Include every `CLAUDE.md` and `.claude/CLAUDE.md` in the
project so that leftover or duplicate imports are found.

An uncommitted `CLAUDE.local.md` is one developer's personal file. List its path
with `null` and leave its text out unless the owner agrees to share it. It
affects only that person's sessions, so give any result for it to them. With
`"native"` the check reports the file, because it stops Claude Code finding
`AGENTS.md` for its owner. With `True` the check cannot see inside it. Ask the
owner whether it repeats an import and call that unverified until they answer. A
committed one reaches everyone, so check it like any other project file.

From the kit folder, substitute your inventory path and set `claude` and
`tracked` from the approved plan. Keep `-B`. A normal import can write unlisted
bytecode files and invalidate kit verification.

```sh
python3 -I -B -c '
import json, runpy, sys
check = runpy.run_path("scripts/layout.py")["layout_problems"]
problems = check(json.load(sys.stdin), claude=True, tracked=False)
if problems:
    sys.exit("\n".join(problems))
' < /path/to/inventory.json
```

`claude` takes one of three values.

- `True` checks for one `@AGENTS.md` import beside every `AGENTS.md`. It reports
  a missing, broken or duplicate import.
- `"native"` expects no import. It reports each `CLAUDE.md` or `CLAUDE.local.md`
  that would stop Claude Code finding `AGENTS.md`.
- `False` checks neither. Use it only when Claude Code is not selected.

Change `True` to `"native"` only after fresh sessions confirm native loading
in every selected mode and launch folder and the user approves removing
the imports. Never change it to clear a failure. A pass with either value
does not show that Claude Code loaded anything. All other checks, including
required reads, are the same for each value.

For a project with agent skills, include each `SKILL.md` in the inventory and
pass the skill folders you have confirmed to `check`, for example
`skill_dirs=["skills/export"]`.
The check reports a missing, empty or linked `SKILL.md`. Inspect a linked one
yourself. This option checks nothing else about the folder.

Treat any returned problem or error as a failed check, except a result for a
personal `CLAUDE.local.md`, which goes to its owner.
If the user chose to keep the lock file or ledger elsewhere, or to keep an old
set as history, `missing record` and `unresolved legacy record` only restate
that choice. Report them and check the chosen records by inspection. While a
move waits for its live check, `shared copy`, `missing import` and `broken import`
can be open questions too. Check 3 in
[Phase 5](bootstrap.md#phase-5--validate-and-hand-off) says when.
The checker expects the exact reminder followed by the unconditional read
under the every-task heading and a nonempty core file. Check by inspection
that the block precedes guidance links and that earlier wording elsewhere
has been reconciled. Older layouts can fail this new check.
Report the difference against the approved release before proposing a move.
If the maintainer approves retaining the previous full root because the
new delivery failed or could not be verified, defer the affected R14 and
R16 updates. For that
route only, pass `retained_root_sha256` from an independently reviewed copy
of the approved root (UTF-8, LF). Never compute the expected digest from
the result under test. Re-review any changed root before accepting a new
digest. A competing core file or read fails. This checks the previous route
and cannot establish that a move succeeded.
Inspect the whole root for subheadings or exceptions that narrow the
every-task read, even if the exact sentence passes.
The checker reads no target files and checks only what you supply. Check trigger
meaning, renamed or partial copies, client-specific formats and link anchors
by inspection too. Adoption installs no test or tool.

Keep critical local safeguards and approval limits in full in the root.
Where a machine can check
one, propose a test or lint rule in the existing setup. It enforces the rule
only when it runs automatically and blocks failures. Consider hooks only
after observing skipped reads. Each client needs separate setup and testing.
An edit hook may miss shell changes, and loading a file cannot ensure
compliance. Any enforcement change needs separate approval.

### Clean up root AGENTS.md

Sort each passage by when it must be seen, not by its length.

| Passage | Where it goes |
| --- | --- |
| A safeguard that must be visible even if a required read fails | Stays in the root, in full |
| Other shared rules for every task | One complete copy in `.agent-rules/core.md`, with the unconditional read in the root |
| A rule for some files or one folder | Its scoped owner, with a “must read” line in the root |
| A procedure for one kind of work | An existing topic guide with a required read beside the root safeguard, or an agent-only rule file with its read under File-specific guidance |
| Prior decisions and rejected proposals | The decision record, required before reopening a decision. Keep current limits visible |
| A location | The repository index, with one optional link. Reconcile any temporary navigation file with the index and preserve distinct instructions at their owners |
| Empty placeholders or obsolete advice | Propose removal after checking for active instructions, approvals and inbound links |

These examples show proposed results. They approve no change to either project.
Each move, index and new guide needs its own approval.

Check the entire file on first adoption and updates. Include text above the
first heading, local additions and passages outside generated blocks. For each
part kept in the root, explain what an agent would miss before opening the
next file. Group ordinary entry points and unchanged safeguards together.
Do not move a long protected section just to meet a size target. Do not move
old decisions into the core either. Every task would still load them.

#### A paragraph that mixes locations with a warning

This bullet comes from the `utility-skills` `AGENTS.md` at `08b197e7a910`.

```markdown
- `.claude-plugin/`: Claude Code's plugin manifest and the marketplace all apps use. `.github/plugin/` and `.codex-plugin/`: the Copilot and Codex manifests. `agents/<app>/` and `hooks/<app>.json`: each app's agents and hooks, named in its manifest. Don't use a default path such as `hooks/hooks.json`: an app can load it even when its manifest doesn't name it. `utility-skills-installer`: installs or uninstalls the plugin in each app. `ROADMAP.md`: ideas not yet picked up.
```

Most of it says where things are. One sentence is a warning. An app could load a
hook file that its manifest never named, so agents must see the warning before
they change hooks, agents or a manifest.

The locations become rows in the index.

```markdown
| Group | Directory | Contents |
|---|---|---|
| Tooling | [`./`](../) | `utility-skills-installer`, which installs or uninstalls the plugin in each app, and project files |
| Plugin | [`.claude-plugin/`](../.claude-plugin/) | Claude Code's plugin manifest and the marketplace all apps use |
| Plugin | [`.github/plugin/`](../.github/plugin/) | Copilot manifest |
| Plugin | [`.codex-plugin/`](../.codex-plugin/) | Codex manifest |
| Plugin | [`agents/`](../agents/) | One folder of agents per app |
| Plugin | [`hooks/`](../hooks/) | One hook file per app |
```

The warning stays in root `AGENTS.md` under Working rules, word for word. The
sentence before it carries the context the old paragraph supplied.

```markdown
- **Hooks and agents:** `agents/<app>/` and `hooks/<app>.json` hold each app's agents and hooks, named in its manifest. Don't use a default path such as `hooks/hooks.json`: an app can load it even when its manifest doesn't name it.
```

A rule in `hooks/AGENTS.md` would miss someone editing a manifest or `agents/`,
so the root is the right owner. A link such as “see the index for hook paths”
would resolve and still lose the warning. The README already links to the
roadmap, so that location needs no new home.

The rest of the file keeps its protections.

| Part | Outcome |
| --- | --- |
| The opening lines on how Claude Code, Codex and Copilot receive the guidance | Keep. They record the selected clients |
| Working rules, release rules, skill rules and Git limits | Keep critical limits in full in the root. Propose shared every-task rules for the core and verify delivery before moving them |
| Both “must read” lines, with every path and trigger, including “even for a one-line change” | Keep unchanged |
| Other directory bullets | Check the index covers each fact. Keep any rule they contain |

#### A root file that also holds a procedure

This toolkit's own root `AGENTS.md` at `61c04b4` mixes release limits with the
steps for making a release. Agents need the limits on every change. The procedure applies to release
work and changes that affect packaging or checks.

| Part | Proposed outcome |
| --- | --- |
| The opening lines on what the file covers | Keep |
| “Releases happen only when the maintainer asks” | Keep in full, including what counts as release preparation and that approving a change is not a release request |
| “One release per batch of changes” and “Keep `main` consistent with its release” | Keep branch, local merge, authorization, hook test and tag safeguards visible. Move version batching, file classification and hook details to the release owner |
| “Preparing and merging a release” | Keep the limits on GitHub merges, paired pushes and stable IDs and anchors visible. Move the numbered procedure to the same release owner |
| “Considered and not adopted” | Preserve refusals, reasons, deferrals and the new-information condition in the decision record. Keep any current safeguards in force |
| “To do” | Check for obligations even when the list is empty. Propose removing the unused section. Preserve future-item conventions if work moves to a roadmap |

Suppose these are agent-only procedures and the repository has no suitable
guide. The root keeps its full approval and Git safeguards. Add these two
lines under **File-specific guidance**.

```markdown
- **Release** — Before planning, preparing or reviewing releases, proposing or reviewing release policy, classifying release content, adding binary files to the skill folder, changing hooks, packaging or licensing, or merging, tagging or pushing, you must read `.agent-rules/release.md`.
- **Previous decisions** — Before proposing, changing, reviewing or revisiting toolkit rules, release policy, workflows, checks or tooling, you must read `.agent-rules/decisions.md`. Reopen a decision only with new information.
```

If a contributor guide already owns releases, keep it and put its required
read beside the release safeguard instead. Avoid a second procedure. Check
what the release hooks protect before adding any owner. A change to the
repository-only list needs separate approval. Check references in
`versioning.md`, the hook tests and any adoption records.

Try a release review, a proposal to change release policy and a question
about a sample value. Expect the release owner for the first, both owners
for the proposal and neither as a requirement for the question. All three
still require the core. Record unexpected reads separately from missing
or late reads. Test structural coverage and client behavior separately.

#### Check that nothing was lost

Read each original requirement beside its new text. Links can all work while the
protection is gone. These edits to the toolkit example would each fail.

| Lost | Before | After a careless edit |
| --- | --- | --- |
| Condition | “Prepare a release only when the maintainer explicitly asks for it in the current conversation” | “Prepare a release only when the maintainer asks for it” |
| Exception | “Release content is every tracked file except the repository-only files listed below” | “Release content is every tracked file” |
| Approval gate | “Do not commit, merge or push unless asked.” | Line removed because the release guide describes how to push |
| Required read | “Before planning, preparing or reviewing releases, proposing or reviewing release policy, classifying release content, adding binary files to the skill folder, changing hooks, packaging or licensing, or merging, tagging or pushing, you must read `.agent-rules/release.md`.” | `For releases, see the [release guide](.agent-rules/release.md).` |

Treat a toolkit rule adopted into the file as one unit. Keep its heading and body
word for word, or move the whole rule to its new owner. Put local text under a
separate heading. If a location was written into the body of an adopted rule,
report the difference from the source and wait for a decision.

If two passages disagree and the project does not say which one governs, keep
both and ask.

### Keep project memory useful

Some repositories keep a memory file for agents, such as notes on past work. The
same ownership rules apply. If there is no such file, do not add one. Personal,
user-global and provider-managed memory is never part of this review.

Ask which future decision an entry improves. Suppose a project's notes hold these
four entries.

| Entry | Kind | Where it belongs |
| --- | --- | --- |
| “Keep CSV export streaming. Loading a whole file runs out of memory on the smallest supported server.” | Guides a future decision | The owner of export rules, such as `packages/export/AGENTS.md`, reached by its “must read” line. Remove the second copy from the notes |
| “Next, rename the flag in the two remaining callers.” | Temporary task step | The task |
| “The test suite took four minutes today.” | Session observation | The session. Do not persist it |
| “Finished the YAML exporter and updated its tests.” | Completed work | The task history. The changelog records the change for users |

Only the first stays in routine guidance. It guides work on one feature, so it
loads through a scoped read. If breaking it could never be allowed, it would go
in the root in full.

When behavior changes, review the guidance and memory that describe it. An entry
that repeats or contradicts its owner is a candidate for removal. A short
reminder that links to its owner, a warning that still applies, a supported
migration and an exception that has not ended are not. Keep adoption records and
approvals. If you cannot tell whether an entry still matters, keep it and ask.
A review proposes these changes. Removing an entry needs approval. See a
[worked review](#review-project-memory).

## Repository layout

Use [R21](bootstrap.md#r21--repository-layout) for placement decisions.
These example trees show selected paths relative to the repository root.
Each starts with the reminder and mandatory core read. The trees omit maintenance and records.
Follow the links described below from each project's README. Omit the
roadmap and its link when the project has none.

### Small Python command

```text
README.md
AGENTS.md
.agent-rules/core.md
.agent-rules/python.md
docs/
  REPO_INDEX.md
  usage.md
  ROADMAP.md             (optional)
pyproject.toml           (test configuration)
tool.py
tests/test_tool.py
scripts/build_report.py
assets/report.html       (template)
build/report.html        (generated)
```

The quick start in `README.md` runs `python tool.py` and links to `tool.py`,
the entry point and source. Its other links lead to `tests/test_tool.py`,
`docs/usage.md`, the optional roadmap, `AGENTS.md` and the
[repository index](#small-project-index). Before editing any Python file,
follow **File-specific guidance** in `AGENTS.md` to `.agent-rules/python.md`.
To change the report, edit the template in `assets/` and rebuild with
`scripts/build_report.py`.

### Repository with multiple skills

```text
README.md
CHANGELOG.md
AGENTS.md
.agent-rules/core.md
.agent-rules/python.md
docs/
  REPO_INDEX.md
  contributing.md
  ROADMAP.md             (optional)
pyproject.toml           (shared test configuration)
skills/
  export/
    README.md
    AGENTS.md
    SKILL.md
    agents/openai.yaml   (client settings)
    scripts/export.py
    assets/page.html
  outline/
    SKILL.md
  preview/
    README.md
    SKILL.md
    scripts/preview.py
    references/formats.md
shared/render.py
tests/
  export/test_export.py
  preview/test_preview.py
tools/package.py
dist/                    (generated packages)
```

Each skill folder needs `SKILL.md` at its root. Everything else is optional.

| Path in a skill folder | Purpose |
|---|---|
| `SKILL.md` | Required entry point with the skill's instructions |
| `scripts/` | Executable code |
| `references/` | Supporting documentation read on demand, such as the preview skill's `formats.md` |
| `assets/` | Templates and static resources, such as the export page |
| Other files and directories | Allowed, such as a README, `AGENTS.md` or settings a client expects at a fixed path |

`skills/outline/` is complete with one file, even if its `SKILL.md` is long and
contains code. Do not add empty directories to match its neighbors or split the
file to fill them. If an existing standalone script sits elsewhere in a skill,
`scripts/` is a suggestion. Moving it needs approval.

Root `README.md` links to `skills/outline/SKILL.md`, the export and preview
READMEs, `docs/contributing.md`, the optional roadmap, root `AGENTS.md` and
`docs/REPO_INDEX.md`. The index gives each skill folder its own row, because the
three have different purposes. Each skill README links to its `SKILL.md` entry
point, its script, the shared renderer and its tests. For example, from
`skills/export/README.md` follow `scripts/export.py`, `../../shared/render.py`
and `../../tests/export/test_export.py`. The preview README points to
`scripts/preview.py` and `../../tests/preview/test_preview.py`.

After the mandatory core read, two scoped reads under **File-specific
guidance** apply to these edits.

- **Code and contracts** — Before designing, editing or reviewing Python code, interfaces or data contracts, even before choosing files, you must read `.agent-rules/python.md`.
- **Export** — Before editing or reviewing any file under `skills/export/`, you must read `skills/export/AGENTS.md`.

Read both for the export script, only the Python topic for its test or
the preview script, and only the folder instructions for the export template.

### Find and place items at any depth

To test a tree, pick a real item. Can a newcomer predict where it is and where a
related one belongs? These examples illustrate R21. They set no required tree,
depth or number of siblings.

**A tree with competing destinations**

```text
src/
  auth/login.py
  authentication/login_form.py
  authentication/sessions.py
  common/helpers/misc/
    dates.py
    payments.py          (card validation and refunds)
```

| Lookup or placement | Why it is ambiguous |
|---|---|
| Add a login lockout | `auth/` and `authentication/` both hold login code, and neither name rules the other out |
| Fix a refund | Payment duties sit in a catch-all beside date formatting, with validation and refunds in one file |
| Add another date format | `common/`, `helpers/` and `misc/` are three levels that say nothing about the contents |

One possible regrouping gives each item one predictable home.

```text
src/
  dates.py
  features/
    authentication/
      login/
      sessions/
    payments/
      validation/
      refunds/
```

The lockout belongs in `src/features/authentication/login/`. A refund fix belongs
in `src/features/payments/refunds/`, separate from its sibling
`src/features/payments/validation/`. Dates stay in one shallow file because they
need no further grouping.

A read-only review reports this without changing anything.

- **Affected paths:** the five files above.
- **Could change:** imports of `auth`, `authentication` and
  `common.helpers.misc`, public import paths, test discovery, packaging settings,
  entry points and links in guides.
- **Validate:** search for the old paths, then run the existing tests and package
  build after the move.
- **Approve separately:** each move or rename, and splitting `payments.py`, which
  changes code. If an index is out of date, correcting it is a separate repair.
  An index that lists both login directories accurately still does not say where
  the lockout goes.

**A framework-led tree that passes**

```text
manage.py
accounts/
  models.py
  tests/test_login.py
shop/
  models.py
  management/commands/send_receipts.py
  templates/shop/cart.html
  tests/test_cart.py
```

This Django project gets no finding. Each app owns one area and comparable apps
use the same names, so login work goes to `accounts/` and cart work to `shop/`.
Django discovers commands in `management/commands/`. The repeated `shop` under
`templates/` keeps template names from clashing between apps. Depth and repeated
names have a purpose here.

### Repository index

The index answers where things live today. R21 governs where they belong. Root
`README.md` and root `AGENTS.md` link to the same file, by default
`docs/REPO_INDEX.md`. These examples illustrate R21. Adapt the groups, rows and
depth to the project.

#### Small project index

For the [small Python command](#small-python-command), `docs/REPO_INDEX.md`
needs one table.

```markdown
# Repository index

| Group | Directory | Contents |
|---|---|---|
| Source | [`./`](../) | The command in `tool.py` and the project configuration |
| Source | [`scripts/`](../scripts/) | Script that builds the report |
| Inputs | [`assets/`](../assets/) | Report template. Edit it here, then run `scripts/build_report.py` to regenerate `build/report.html` |
| Testing | [`tests/`](../tests/) | Tests for the command |
| Guides | [`docs/`](./) | Usage guide, this index and any roadmap |
| Guides | [`.agent-rules/`](../.agent-rules/) | Shared rules that `AGENTS.md` tells agents to read |
```

Links start from the index's own folder, so `../tests/` reaches `tests/`.
`build/` has no row because it is missing from a fresh checkout. The `assets/`
row says how to recreate it.

| Entry point | Link to the index |
|---|---|
| `README.md` | `[Repository index](docs/REPO_INDEX.md)` |
| `AGENTS.md` | `To find a directory, see the [repository index](docs/REPO_INDEX.md).` |

The `AGENTS.md` line is optional navigation. Keep the unconditional core
read and each scoped read, even where the index lists the same path.

#### Multi-component project index

```text
README.md
AGENTS.md
.agent-rules/core.md
.agent-rules/python.md
docs/
  REPO_INDEX.md
  ARCHITECTURE.md
  contributing.md
  atlas.html                   (optional Repo Atlas)
packages/
  api/
    src/
    tests/
  formats/
    csv/                       (src/ and tests/)
    json/                      (src/ and tests/)
    xml/                       (src/ and tests/)
  web/
    src/
      features/
        checkout/
        search/
      generated/client/        (generated and committed)
    e2e/
schemas/
tests/
tools/generate_client.py
node_modules/                  (dependencies)
```

Its `docs/REPO_INDEX.md` goes deeper only where that helps.

```markdown
# Repository index

| Group | Directory | Contents |
|---|---|---|
| Core | [`packages/api/`](../packages/api/) | Order service, with its source and tests |
| Core | [`packages/formats/`](../packages/formats/) | One folder per export format, each with `src/` and `tests/` |
| Core | [`packages/web/`](../packages/web/) | Browser app |
| Core | [`packages/web/src/features/checkout/`](../packages/web/src/features/checkout/) | Basket and payment screens |
| Core | [`packages/web/src/features/search/`](../packages/web/src/features/search/) | Search screen and its query handling |
| Inputs | [`schemas/`](../schemas/) | API definitions. Edit these to change the web client |
| Generated | [`packages/web/src/generated/client/`](../packages/web/src/generated/client/) | Web client. Do not edit. Regenerate from `schemas/` with `tools/generate_client.py` |
| Testing | [`packages/web/e2e/`](../packages/web/e2e/) | Browser tests, kept here for the [test runner](contributing.md#browser-tests) |
| Testing | [`tests/`](../tests/) | Tests that span packages |
| Tooling | [`tools/`](../tools/) | Client generator |
| Guides | [`docs/`](./) | Architecture, contributing guide and this index |
| Guides | [`.agent-rules/`](../.agent-rules/) | Shared rules that `AGENTS.md` tells agents to read |
```

- **Mixed depth.** Someone changing search needs
  `packages/web/src/features/search/`, five levels down. `tests/` has one
  purpose, so one row is enough.
- **Collapsed repeats.** The three format folders share one structure and one
  row. If `xml/` gained a different purpose or layout, it would earn its own.
- **Inputs and outputs.** The generated client is committed, so it has a row
  that names its input. `node_modules/` is not, so it has none.
- **Real exceptions.** Browser tests do not sit in `tests/`. The row gives their
  actual path and links to the reason in the contributing guide.

**With or without a Repo Atlas.** An Atlas shows how components fit together.
The index says where they live. When both exist, the README names each one's
purpose.

```markdown
- [Repository index](docs/REPO_INDEX.md) lists what each directory holds.
- [Repo Atlas](docs/atlas.html) shows how the components fit together.
```

Without an Atlas, leave out the second line. The index and its lookups stay the
same. An Atlas does not prove that the index covers every area, and it needs no
second directory list.

#### Reuse and update an index

If a project already keeps an equivalent index at `docs/code-map.md`, link both
entry points to that file and correct it in place. Do not rename it or add
`docs/REPO_INDEX.md`. An equivalent index is a dedicated Markdown document that
covers the directories by purpose. If two files compete, ask which one to keep.

Update the index in the same change as the directories.

| Change in the multi-component project | Index edit |
|---|---|
| Add `packages/worker/` | Add a row under Core |
| Add `packages/formats/yaml/` with the same structure | None, the collapsed row already covers it |
| Move `tools/` to `scripts/` | Change the path and link in its row, and the command in the Generated row |
| Rename `search/` to `discovery/` | Change the path and link in its row |
| Remove `packages/web/e2e/` | Remove its row |
| Use `tests/` for load tests only | Change its description |
| Edit a file without changing what its directory is for | None |

If the index already matches the tree and its links work, a review proposes no
change. See [how a review handles index problems](#worked-guidance-repairs).

#### Clean up a mixed README section

Judge each part of a section by what it helps readers do. This section in the
multi-component project's README mixes three jobs under one heading.

```markdown
## Where things live

Start with the [web app](packages/web/) or the [API](packages/api/).

| Document | Answers |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | How do requests flow between components? |
| [Contributing](docs/contributing.md) | How do I set up, test and submit a change? |

- `packages/api/` has the order service, with source in `src/` and tests in `tests/`.
- `packages/formats/` has one folder per export format.
- `packages/web/src/features/` has the search and checkout screens.
- `tools/` has the client generator.
```

| Part | Reader need | Outcome |
|---|---|---|
| Links to the web app and API | Get started | Keep |
| Table of documents and questions | Choose a document | Keep in the README. Do not copy its descriptions into the index |
| Directory list | Find a directory | Check that the index covers each fact, then replace the list with a link |

After the approved change the section reads as follows.

```markdown
## Where things live

Start with the [web app](packages/web/) or the [API](packages/api/).
To find any other directory, see the [repository index](docs/REPO_INDEX.md).

| Document | Answers |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | How do requests flow between components? |
| [Contributing](docs/contributing.md) | How do I set up, test and submit a change? |
```

The heading can stay. If a project prefers one such as “Documentation guide”,
update links to the old heading or keep its anchor. The README and index both
link to the web app and API, which is useful because newcomers and people
looking for a directory start in different places. A one-line summary beside a
link to its owner is fine too.

A review reports this cleanup and changes nothing. Creating the index or editing
the section needs separate approval.

### Review a repository layout

Start with the repository's file list and the exceptions in each owning
guide. Include project guides found outside `docs/`, even if nothing links
to them. Repeat the review for each component.

**Mechanical checks**

1. Check for root `README.md`. Compare project guides, the project changelog
   and any roadmap with R21's paths, matching case. Flag a root `ROADMAP.md`
   even if its link works. Skip the roadmap check when none exists.
2. Walk from the root README through any component READMEs to the entry
   point, source, tests, guides and applicable agent instructions. Resolve
   each local link from its own file and check any heading it names.
   Check required reads in `AGENTS.md` too. Flag missing routes and broken
   links, including links to an absent roadmap.
3. Compare tool paths with the project's configuration and documented
   discovery checks. For example, if the VS Code extension root is
   `editors/code/`, then `editors/code/package.json` passes.
4. Check each confirmed skill folder for `SKILL.md` at its root. Flag a missing
   one. Pass a folder that holds only that file or also holds other files. The
   [skill folder checks](remediation.md#assess-agent-skill-folders) say how to
   confirm a folder and what to leave alone.
5. Follow the repository index link from root `README.md` and from root
   `AGENTS.md`. Both must reach the same file. Resolve every link in the index
   from its own folder and compare the rows with the actual directories. Flag a
   second directory inventory.

**Reviewer judgement**

- At every depth, does each item you look up or place have one clear home? Name
  the competing paths where it does not. Accept framework-required paths.
- Using only the index, can you find one shallow area and one deep one, with
  their source, tests and guides? Does each README section still answer the
  questions it did before?
- Do the links reach the code that runs, tests the runner discovers and
  all guidance that applies to the intended edit?
- Are component documents, scripts and assets with their owners? Can a
  contributor tell which inputs to edit and which outputs to regenerate?
- For each deviation, does the owning guide give the path, reason and a
  check that confirms the exception? Leave unverified exceptions open.

Hand off each finding with the expected and observed paths, the check and
its result. Separate confirmed exceptions from proposed fixes. Get approval
before moving files, then repeat the affected checks after changes.

### Why these locations?

The comparison below uses `utility-skills` at `ceecb74f45e8` (its `README.md`,
`AGENTS.md` and `tests/README.md`). The toolkit adopts its navigation patterns
and adapts the paths to each project's tools.

| What to find | What carries over and why |
|---|---|
| Start here | The toolkit uses the root `README.md` as a map to commands, code, tests and guides. Utility-skills links from there to each skill's README for local detail. [GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) also recognizes `docs/` and gives a README in `.github/` priority, so readers landing there benefit from a link back. |
| Plans and changes | Utility-skills links to both `ROADMAP.md` and `CHANGELOG.md` at the root. The toolkit groups an optional roadmap at `docs/ROADMAP.md` with project guides so future work has one predictable home. A project changelog stays visible at the root when used. A package's own release notes travel with it, as in [this kit](CHANGELOG.md), so installed readers can check their version. |
| Source and inputs | The [Agent Skills specification](https://agentskills.io/specification) requires `SKILL.md` in each skill. Utility-skills uses the optional `scripts/` and `references/` beside it. Grouping tools and assets by owner and distinguishing [generated outputs](bootstrap.md#r12--secrets-artifacts-and-execution-safety) helps readers find the inputs to edit. |
| Python code and tests | [Python's packaging guide](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) shows how flat and `src/` layouts affect imports. Point to the actual package so readers know which code runs. A shared `tests/` like utility-skills gives one starting point when no convention exists. Link to component tests wherever the [test runner discovers them](https://docs.pytest.org/en/stable/explanation/goodpractices.html). |
| Configuration | Utility-skills keeps each plugin manifest where its client looks. Likewise, [VS Code](https://code.visualstudio.com/api/references/extension-manifest) requires `package.json` at the extension root, which can be a subdirectory. Naming that path and its discovery check shows which configuration controls the component. |
| Agent instructions | Utility-skills routes agents from `AGENTS.md` to matching topics in `.agent-rules/`. The [guidance layers](bootstrap.md#deliver-rules-in-layers) let agents find the applicable instructions for a file without copying them into every component. |

## Deployment options, ranked

Ranking favors portability, low maintenance and evidence-based rule selection for
existing Python projects. It is not a claim that one method fits every team.

| Rank | Option | Advantages | Trade-offs / best fit |
| --- | --- | --- | --- |
| **1 — delivered** | Personal agent skill that starts the bootstrap | One command to install, or a source archive without Node.js or git; one command per run; the agent finds the kit's companion files itself; nothing loads until called; one SKILL.md format shared by many clients; inspects rather than imposing a layout | Skill support and invocation still differ by client and version; the `skills` command needs Node.js and git; agent execution is nondeterministic; audit consumes context. Best default where the intended clients support skills. |
| **2 — delivered** | The same bootstrap, pasted or explicitly attached | Works with any capable approved coding agent; self-contained; no installation/dependencies | Each run needs the full prompt, and tracked runs need the kit's location and resources supplied by hand. Best for clients without skill support. |
| **3** | A client's plugin marketplace, such as Claude Code's, pointing at a release tag | Install and update from inside the client | Client-specific; adds a manifest to maintain and its own trust review. Best when most users share one client. |
| **4** | Versioned template repository or generator | Reviewable releases; consistent fleet distribution; deterministic structure checks are possible | Static scaffolds do not infer correct local policy; generated copies drift; a generator adds code, updates and tests. Best for an organization intentionally funding central maintenance. |
| **5** | Manually copy a checklist/document skeleton | Easy to inspect; works offline without an agent; no integration required | Most manual work, omissions and stale copies; weak repository discovery unless the maintainer performs it. Best where automation or file-editing agents are unavailable. |

Options 1 and 2 are delivered here, with passive release tracking through
release tags, CHECKSUMS and each target's lock file. Options 3–5 are deployment
alternatives, not prerequisites or hidden next steps. Keep SKILL.md a thin
launcher that reads the maintained bootstrap, and avoid hard-coding a model,
private absolute path or global policy into a shared install.

## References

Agent-delivery details were checked against these official sources on
2027-01-02. Recheck the target's actual version and settings at deployment.
Current web documentation may describe features unavailable in an installed
client.

- [VS Code instruction formats, harnesses and inclusion](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- [GitHub feature-by-feature instruction support](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Copilot CLI discovery, imports and session refresh](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- [Copilot CLI instruction locations and path matching](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#custom-instructions-locations)
- [Claude Code memory, native imports and AGENTS.md conditions](https://code.claude.com/docs/en/memory)
- [Codex instruction discovery and working-directory chain](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Grok Build rule types and AGENTS.md](https://docs.grok.com/build/agents-window/rules)
- [Antigravity rule locations and triggers](https://antigravity.google/docs/rules)

Skill packaging and installation details were checked against these official
sources on 2027-01-02.

- [Agent Skills format specification](https://agentskills.io/specification)
- [Claude Code skills: locations, frontmatter and symlinks](https://code.claude.com/docs/en/skills)
- [Codex skills: locations, symlinks and implicit invocation](https://learn.chatgpt.com/docs/build-skills)
- [VS Code agent skills: locations and manual invocation](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Copilot agent skills: project and personal locations](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)
- [Adding skills to Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- [Copilot CLI skill frontmatter fields](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#skill-frontmatter-fields)
- [Grok Build skills: locations and `disable-model-invocation`](https://docs.grok.com/build/agents-window/skills)

The `skills` command's sources, tag pinning (`owner/repo#ref`), flags and
copy-versus-link behavior were checked against its version 1.7.4 on 2027-01-02.

- [`skills` command reference](https://github.com/vercel-labs/skills/blob/v1.7.4/docs/commands.md)
- [Requirements and telemetry](https://raw.githubusercontent.com/vercel-labs/skills/v1.7.4/README.md)
- [Source and tag parsing](https://raw.githubusercontent.com/vercel-labs/skills/v1.7.4/src/source-parser.ts)
- [Client directories](https://raw.githubusercontent.com/vercel-labs/skills/v1.7.4/src/agents.ts) and [installation paths](https://raw.githubusercontent.com/vercel-labs/skills/v1.7.4/src/installer.ts)
