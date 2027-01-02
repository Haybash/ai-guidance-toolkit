# AI Guidance Toolkit adoption

## License check wording · 2027-01-02

Under TASK-54.4 the maintainer approved correcting what
[release.md](../release.md#release-checks-and-file-boundaries) says the license
check covers. Only that section's digest was updated, in the four entries that
list it. No rule text, required read or decision changed, and this checkout
still follows v2.18.0. The same task produced the
[assessment record](#adherence-assessments) below.

## README link to the index · 2027-01-02

Under TASK-42.4 the maintainer asked for release 2.19.0 to be prepared, so root
`README.md` now links to the [repository index](../../docs/REPO_INDEX.md). This
ends the temporary exception described in the next entry, and its notes are
removed. Two recorded sections changed for that reason: "Current paths" in
[layout.md](../layout.md) and "Preparing and merging a release" in
[release.md](../release.md). Only their digests were updated. No rule text,
required read or decision changed, and this checkout still follows v2.18.0.

## Repository layout · 2027-01-02

Under TASK-42.2 the maintainer approved adding the
[repository index](../../docs/REPO_INDEX.md) and treating root `docs/` as
repository-only. The [release boundaries](../release.md#release-checks-and-file-boundaries)
and the hooks list it together. No file moved, and there is no roadmap. No
required read, rule text or released file changed, so no live client check ran.

Root `README.md` is release content, so its link to the index waits for the next
release. [Current paths](../layout.md#current-paths) records this temporary
exception and how to end it.

The [index test](../../tests/guidance/test_repo_index.py) checks the link from
`AGENTS.md`, the pending README link, the link in each row and that every folder
with tracked files is covered. A reviewer still judges the descriptions and
depth. GitHub could require a check here because the repository is public. The
maintainer chose local checks only, in line with the
[earlier decision](../decisions.md#considered-and-not-adopted) against CI checks.

## Reconciliation with v2.18.0

Under TASK-42.3 the maintainer approved checking this checkout against
[the tagged release](https://github.com/Haybash/ai-guidance-toolkit/tree/v2.18.0)
at `2d50824c434b1a27773fed4c835ab625119bd0e7`. The external copy matched the complete checksum inventory.

[The root](../../AGENTS.md#required-on-every-task) already puts the exact
reminder before the core read. [R16](maintenance.md#r16--effective-agent-aware-instruction-delivery)
now requires that wording and order. Release approvals and tag safeguards stay visible. The release procedure and prior decisions retain their separate triggers.

Offline checks covered the root sections, read paths, rule text and recorded
owners. The other 21 decisions stand. No read route changed and no live
client checks or application assessment ran in this update.

## Shared delivery with v2.17.0 · 2027-01-01

The maintainer approved the shared delivery change across the five adoption PRs.
Used the external [v2.17.0 tag](https://github.com/Haybash/ai-guidance-toolkit/tree/v2.17.0)
at `d7b4eb9278d19a22457cfc0874ced00b0a816000`. Verified the annotated
tag and every checksum. The [lock](ai-guidance.lock.json) records the digest.
Reconciled all 22 decisions against v2.16.0. R14 revision 4 and R16
revision 6 replace the earlier root placement instructions. The
[root](../../AGENTS.md#required-on-every-task) keeps local safeguards and
requires the [core](../core.md) before any work. The core owns R01, R02,
R10–R14, R17 and R18. Labelled reads cover the other applicable topics.
Existing exceptions and local additions stand. No remediation was performed.

Checked the tagged layout and owner digests. Disposable headless probes
used the full core with an end marker, the required-read block and synthetic
topic and task files. Claude Code 2.1.358 and Codex CLI 0.180.0
read through the core before a root question, a nested one-line text edit
and a nested Python test review. The edit changed the requested value.
The test review reached the code and testing topics before the test file.
These checks used tool logs, not startup diagnostics. They do not establish
delivery of the whole checkout, interactive clients or IDE behavior.

## Local guidance review · 2027-01-01

Release authorization, branch and tag protection, local merge rules and the hook test gate stay visible. Release procedure and past decisions have separate triggers. The empty To do section was removed with approval. No recorded decision was discarded. This supersedes the earlier direction to keep these sections together.

The maintainer approved this section review under TASK-42.3. The v2.17.0 rule texts and existing exceptions remain unchanged. The lock reflects the new owners.

A disposable Codex CLI 0.180.0 release probe initially lacked evidence of
the required read. After clarifying read order, release review, revisiting
a decision and a combined release policy review passed. A root question
showed a core read but missed the requested confirmation. The ordered
retry passed. Some trials opened additional topics.
These were tool-output checks with synthetic tasks. Other clients and
startup diagnostics were not rechecked in this pass.

## Opening referenced files · 2027-01-01

The maintainer approved a visible reminder under [Required on every task](../../AGENTS.md#required-on-every-task)
before the core read. It reinforces R01 and R16. The source remains v2.17.0.
Release policy proposals and reviews require both the release procedure and previous decisions.
Existing safeguards and required reads still apply.

## Previous adoption and decisions

The following records describe the earlier delivery. The current entry
supersedes their placement, release and client verification details.

The [lock](ai-guidance.lock.json) records the source and local owners.
[Release v2.16.0](https://github.com/Haybash/ai-guidance-toolkit/tree/v2.16.0)
at `dd6b1876b3cdf93541f96a07f8d88cd2c72bfb0f` was verified outside the
checkout against its annotated tag and all eleven checksum entries.
Each selected rule has one complete source body unless replaced below.
The [root](../../AGENTS.md) lists the required reads for shared topics.
No folder-only rule or additional checkout client file was found.

## First adoption for the toolkit checkout

In the TASK-42.3 conversation on 2027-01-01 the maintainer approved
the hook fix and tests on a separate branch (#9), then the first
adoption and disposable trials (#10). The base is `dd6b187`. The hook suite passed
109 checks before adoption. The repository-only list includes the root
.agent-rules directory, its lock and this ledger. A directory with the same
name under the skill is still release content.

The old root contained maintainer instructions and release decisions.
Keep those sections intact, including every approval, validation, revision,
tag and Git restriction. They govern this checkout. The catalog, product
examples, history and regression cases concern deployment to other
repositories. Keep them intact and outside the adoption inventory.
There was no previous adoption, assessment, scoped checkout guidance or
nested entry point.

- R01–R02, R10–R14 and R17–R18 apply at the root with the stricter
  maintainer rules. Never infer release permission from approval of edits.
- R03–R07 and R19 govern implementation and the Python layout checker.
  Apply language-specific examples only where relevant. Return problems
  through the existing interface. No logging or code change is requested.
- R08 governs packaging and dependencies. R09 covers changes in behavior
  and tests, including release hooks. The required hook suite still applies.
- R15 covers documentation. R16 covers repository guidance and memory.
  Do not treat example instructions in shipped material as checkout policy.
- R20 is excluded because this project does not serve a browser interface.
  R21 and R22 apply to placement and feature decisions. There is no new
  roadmap, index, release preparation, code audit or remediation.

## Verification

The root CLAUDE.md contained only the import. With it absent, Claude Code
2.1.358 headless listed the root AGENTS.md from the root and tests/.
Claude and Codex CLI 0.180.0 opened Python and testing guidance before
each Python test edit and documentation without Python before each README
edit. Some Python edits also triggered a documentation read. All eight
fixture edits and reply markers matched. Retire the import for these
workflows. Other modes and clients remain unverified.

The release content comparison against the base found no differences in
the skill, root README or LICENSE. The inventory includes no adopted copy
of a toolkit file. The scoped documents contain just the applicable rules
and checkout context.

Claude used project and local settings only. Codex ignored user config.
Nested edit sessions had access to the disposable root via --add-dir.
The probes used synthetic test and README files, the proposed guidance
and lock, without the ledger. No general guarantee of adherence follows.

Layout and index decisions remain with TASK-42.2. No roadmap exists.


The static check compares the actual headings and whole rule text, all
owner and source digests, relative links and native layout. A repeat on
the unchanged proposal required no edits. Client checks used synthetic
edits and temporary markers in copies of the proposed guidance. A marker
in a reply alone cannot establish discovery or general compliance.

## Adherence assessments

These records follow the toolkit's remediation workflow. They show what was
assessed and are kept apart from the adoption decisions above.

| Assessment | Kit | Method | Target | Rules | Scope |
| --- | --- | --- | --- | --- | --- |
| A-001 · 2027-01-02 | 2.19.0, CHECKSUMS `db2e5ab6761fd05acbba67dd8caf40ef2ad70f85ffd47e6abdb8146f6ed07024`, tag v2.19.0 at `fe88da0` | Remediation revision 9, plan mode. Nothing was run or changed. GPT Astra 6.3 at medium effort reviewed it independently | `fe88da0`, no uncommitted changes. First assessment | The v2.18.0 rules and local additions in the lock at that commit. R20 excluded. All 21 delivered rules matched their source and all 54 section digests matched | Hooks, layout checker, guidance tests and profiles, root documents and checkout guidance. The skill's documents were read for contradictions. Past approvals and process, live client behavior and use outside this repository were not assessed |

Every finding below was found and last checked in A-001.

| ID | Rule | Finding | Status | Resolution |
| --- | --- | --- | --- | --- |
| F-001 | R09 | Live check outcomes and process cleanup had no tests | Resolved | B-01, `48e0a4d`, `b47b30b` |
| F-002 | R05 | An inconclusive live check hid the failed step | Resolved | B-01, `48e0a4d` |
| F-003 | R04 | Contract docstrings missing in the guidance tests | Resolved | B-01, `48e0a4d` |
| F-004 | R12 | Generated checksums could include Python bytecode | Resolved | B-02, `57cd0a8`, `fd0d6dc` |
| F-005 | R14, R21 | The index described the layout checker wrongly | Resolved | B-03, `a425073` |
| F-006 | R14 | A test note pointed to a finished milestone (editorial) | Resolved | B-03, `a425073` |
| F-007 | R11, R18 | No instruction to run the checker's tests | Not reproduced. The guidance tests guide and the checker's docstring give the commands | None |
| F-008 | R14 | SKILL.md named a removed maintainer file (editorial) | Resolved | B-04, `ed41ebe` |
| F-009 | R06 | The pre-push hook checked the local tag, not the pushed one | Resolved | B-02, `57cd0a8` |
| F-010 | R09, R11 | A partial read could pass with a line from another file | Resolved for unambiguous runs of lines | B-01, `48e0a4d`, `b47b30b`, `1ed2cfe` |
| F-011 | R04, R06 | The offline check rejected undelivered pending rules | Resolved | B-01, `48e0a4d`, `b47b30b` |
| F-012 | R14 | release.md overstated the license check | Resolved | B-02, `57cd0a8` |
| F-013 | R16 | The layout checker accepted one opening paragraph | Resolved | B-04, `ed41ebe`, `ae94206` |
| F-014 | R11 | Some hook tests passed when their command failed | Resolved | B-02, `57cd0a8` |
| F-015 | R14 | versioning.md left the root LICENSE out of a release | Resolved | B-04, `ed41ebe`, `ae94206` |
| F-016 | R21 | README had no link to the tests or root `AGENTS.md` | Resolved | B-04, `ed41ebe` |
