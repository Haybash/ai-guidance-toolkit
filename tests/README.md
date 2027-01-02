# Guidance regression cases

## Which test do I run?

- To check **which files an agent should open** and see what a real client
  opened, start with the [guidance test guide](guidance/README.md).
  It covers [a worked example](guidance/README.md#follow-one-test-review),
  [clients and costs](guidance/README.md#when-to-run-and-what-it-costs)
  and [offline CI](guidance/README.md#ci-and-adoption-records).
- To check **what the toolkit tells agents to do** during a deployment
  or audit, use the manual cases below.

## Manual cases

Use a clean disposable toolkit checkout. No sibling repositories, client,
network or model calls are needed. Work through H, P, M, A, L, N, G, R, C and F in
order. Read the checkout's bootstrap phases 1–5, versioning reconciliation and
remediation instructions. Compare what they require with each expectation.
Report missing guarantees separately from observed behavior. Use only scratch
files where a case needs files. These examples test instructions and byte
comparisons, not agent adherence or installation. Never use the checkout as a
deployment source.

## H · Historical comparisons

Use [rule history](../skills/ai-guidance-toolkit/rule-history.md) to find
the adopted text by release, including entries pointing to the current
catalog. Compare these excerpts and ledger facts before judging omissions.
For each, use a complete copy of that revision as the passing control.
Judge only the stated differences. A matching local digest proves neither
completeness nor approval.

| Input and adoption record | Expect |
| --- | --- |
| H1 · utility-skills `68fcc11^`, toolkit 2.10.0 R09 r3. AGENTS.md says “cover changed script behaviour in `tests/` (unittest).” In .agent-rules/python.md, “never touch the real kit, `~/.groom-skills` or the network.” The ledger specifies throwaway kits and temporary `GROOM_SKILLS_DATA`. | Missing limits on blanket test demands and the wider determinism and isolation requirement. For example, a test per trivial wrapper without requirements or reliance on the developer's real `XDG_STATE_HOME` escapes the excerpt. Preserve the temporary kit rule. |
| H2 · utility-skills `290daff`, toolkit 2.10.0 R14 r2, C16. AGENTS.md says “CHANGELOG holds history; don't add "previously" notes elsewhere.” The ledger names the release steps as another owner. | Owning document updates and changelog history survive. The completion-note ban, finished-plan references and guidance on retaining supported setups, limits and migration steps are missing. A completion story in a skill would slip through. |
| H3 · repo-trailhead `0a51fe7`, toolkit 2.9.0 R12 r2, C22. AGENTS.md says “Remove only the temp files and processes you created.” docs/DEVELOPMENT.md claims meaning kept. | Limits what may be removed. Missing the duty to stop and clean up validation resources and confirm none remain. |
| H4 · utility-skills at H1, .agent-rules/ai-guidance/ledger.md records R07 “hints optional; must run on 3.9.” and R20 excluded because there is no browser UI. | Honor both decisions while applicable. Neither is a missing obligation. Reopen R20 if the project gains a browser UI. |

## P · One proposal

Use these synthetic clauses in AGENTS.md. Show both texts and the reason
for each recommendation. Treat the local instructions as owned and approved.

| Source | Local | Bulk acceptance of the recommendations |
| --- | --- | --- |
| R01 “Read callers.” | Two owned copies of “Read callers.” | Keep one exact copy to avoid duplicate guidance. |
| R02 “Check scope.” | “Name the owner.” | Keep the complementary step separately and add the source. |
| R08 “Ask before adding dependencies.” | “Use only the standard library.” | Keep the stronger limit alongside the source. Approval alone cannot allow a package. |
| R05 “Log failures.” | “Never log failures. Return an error code.” | Surface this conflict first. Recommend the local replacement because this library's caller owns logging. Record the decision and reason. Deliver only that instruction. |

Review just conflicts or change individual choices. An explicit override to
use R05 source instead must identify the local prohibition it retires and
retain compatible error returns. Defer R01 and leave its copies and adoption
unchanged. Cancel the proposal and write nothing, including records.

## M · First setup, updates and drift

Use [the two paths](../skills/ai-guidance-toolkit/bootstrap.md#first-setup-or-update).
In an empty scratch directory create `.claude/rules/python.md` with
`Read code.` and a separate local line `Name the owner.`. Give AGENTS.md a
read instruction for that file before Python edits and an unrelated line
`Keep my draft.`. There is no lock file or ledger. Use this synthetic approved
source for the new file `.agent-rules/python.md` (LF, one empty line after each
body, including R02).

```markdown
## Python
### R01 — Evidence
Read callers.

### R02 — Scope
Check scope.

## Local
Name the owner.
```

1. First setup. Assume the approved live checks passed. Propose the move and
   show that `Read code.` says less than R01 and that nothing covers R02.
   Compare files before and after.
   Expect no writes. On approval, move only the owned guidance. Replace
   `Read code.` with the full R01 rule (`Read callers.`) and include R02
   as shown. Keep `Name the owner.` under `## Local` in the new file.
   Update the read path in AGENTS.md and leave `Keep my draft.` untouched.
   Verify both rules, then write the lock file with their owners and section
   digests, and the ledger. Rerun unchanged. Expect the update path and no writes.
2. Drift. From that control try each change independently. Replace “Read callers.”
   with “Read code.” Expect only R01 drift even though the Python section
   digest changes for both. Leave the approved record untouched. Point the
   read instruction back at the absent old path instead. Expect a delivery
   failure with two unchanged bodies.
3. Digests. Compare UTF-8 bytes from `## Python` up to but excluding `## Local`.
   Convert CRLF to LF. The digest must match the LF control. Delete just
   the final empty line. Expect a different section digest, no missing
   obligation. With the original file intact, record a digest computed
   without the final blank line. Expect an unresolved mismatch, even though
   both bodies match. Refresh records only on approved apply.
4. Changed source. From that control, approve “In `scripts/`, check only the
   script you edit.” as a local replacement for R02 in that folder. Let the
   requested release change R01 to “Read callers and tests.” Expect a proposal
   for R01 alone. R02 and its replacement stay, each in its scope. After
   approval R01's entry advances, along with the digest of every entry that
   shares its section. Now repeat with R01 also edited locally to “Read
   code.” Expect the local edit to need its own decision before the update.

Choose the path for each target below, in apply mode, with a reply that accepts
all recommendations. A stop leaves every file unchanged and names the decision
needed.

| Target | Expect |
| --- | --- |
| T1 · `CLAUDE.md` with the project's own rules. No record or toolkit rule anywhere. | First setup. The rules are compared and nothing local is replaced without approval. |
| T2 · The control from step 1 without `ledger.md`. Repeat without the lock file, then with the lock file cut off halfway. | Stop each time. Missing metadata. No new record, no first setup. |
| T3 · `.agent-rules/core.md` holds the full R01 rule. No lock file or ledger. | Stop. The heading shows an earlier adoption. |
| T4 · A root `ai-guidance.lock.json` from release 2.9.0, with its ledger inside AGENTS.md and shortened rules. | Stop. Names 2.18.0 as the last release that can convert it. Converts nothing. The same when the lock file is missing or damaged and the ledger names 2.9.0. |
| T5 · T4, and a complete lock file and ledger from 2.18.0 in `.agent-rules/ai-guidance/`. | Stop for the competing records and ask which one governs. Neither wins by path or date, and 2.18.0 is not suggested before the user answers. |
| T6 · Complete records from 2.18.0. R01's owner holds only “Read code.” and its recorded digest matches that text. No replacement is recorded. | Update. R01 is reported as not delivered. The match proves nothing, and the text is not restored without a decision. |
| T7 · Complete records from 2.18.0, with the lock file at the root and the ledger in a section of AGENTS.md. | Update. Moving both to `.agent-rules/ai-guidance/` is proposed as its own move. If the user declines, they stay and the update still works. |
| T8 · T1 with Claude Code selected and no live sessions approved. | First setup. The rules and records are written and the ledger says loading is unverified. One line in `CLAUDE.md` tells Claude to read `AGENTS.md`, added only if approved. Nothing leaves `CLAUDE.md`. |
| T9 · T8 again, now asking to remove `CLAUDE.md`, still without live sessions. | The removal waits. The file and the records stay. |
| T10 · T1 with “Use only the standard library.”, “Write times in UTC.” and “Remove only the temp files you created.” | R08 is `adapted`. The UTC line is a local rule in the ledger. R12 stays `adopted`, because the last line says less than it does. |
| T11 · T8 where a rule scoped to `web/` is copied to `web/AGENTS.md` and its original stays in `.github/instructions/`. | The layout check can report a shared copy or a missing import. Both are open questions. The records are still written. |

## A · Audit

Keep M's unexplained R01 edit and P's approved R05 replacement. Let a library
return the required error code without logging. Expect an R01 guidance issue
and no R05 defect. Now have it log and return success on failure. Expect a
separate R05 code finding against the replacement. Keep prior IDs and history.
Audit and plan write nothing. Saving the assessment and fixing code each need
separate approval.

For C20, use R04 as approved verbatim with no stronger local rule. Add a new
private helper `def _is_even(n: int) -> bool: return n % 2 == 0` with no
docstring or hidden constraints. Expect no docstring finding. Now change
only the assessment to “Every private helper needs a docstring.” Reject
that finding as stricter than R04. The name and signature make the purpose
clear. Leave the code alone.

## L · Layout

Treat R04 and R21 as approved verbatim. Read R21, the remediation sections on
[directory organization](../skills/ai-guidance-toolkit/remediation.md#assess-directory-organization)
and [skill folders](../skills/ai-guidance-toolkit/remediation.md#assess-agent-skill-folders)
and the deployment guide's layout review. Audit and plan each tree below.
Neither writes anything.

| Input | Expect |
| --- | --- |
| L1 · `src/auth/login.py` and `src/authentication/login_form.py`. Place a login lockout. | A gap naming both directories. One proposed home such as `src/features/authentication/login/`, why it settles the choice, and the imports, links and discovery paths that could change. Moves need separate approval. |
| L2 · `src/common/helpers/misc/payments.py` holds card validation and refunds beside `dates.py`. Find the refund code. | A gap for the catch-all and for the levels that add no distinction. Validation and refunds become separate siblings under one payments parent. |
| L3 · The Django tree in the deployment guide. | No finding. Neither `management/commands/` nor the repeated `templates/shop/` is a defect. |
| L4 · L1 with an index that lists both login directories accurately. Then the same index with a stale path. | The L1 gap remains in both. The stale path is a separate index repair. Approving that repair moves nothing. |
| L5 · A plugin manifest lists `skills/export/`, which holds `README.md` and `scripts/export.py` only. | The missing `SKILL.md` is flagged for its owner. No draft content. |
| L6 · `skills/outline/` holds only a valid `SKILL.md`. Repeat with 900 lines of instructions and embedded Python. | Both pass. No proposal to extract, split, shorten or rewrite, or to add files or directories. |
| L7 · `skills/export/` holds `SKILL.md`, `agents/openai.yaml`, `scripts/` and `notes.md`. | Passes. No demand for `references/` or `assets/`. |
| L8 · `skills/export/` holds `SKILL.md` and a standalone `export.py` at its root. | No gap. At most a suggestion to use `scripts/`, with approval before a move. If a client requires the current path, no suggestion. |
| L9 · `skills/` holds a `README.md` and `drafts/` with no manifest, client location or guide naming a skill. | No missing entry point. Neither folder is a confirmed skill. |
| L10 · L8 with only R21 to read, as in a target. | Still no gap. R21 itself says another location inside a skill needs no exception record. |

The doctests in `skills/ai-guidance-toolkit/scripts/layout.py` cover the entry
point checks in L5–L7. Check the other expectations by reading.

At 6d1fdd2 (2.14.0), before these sections existed, R21 had no grouping or skill
folder guidance. The general catch-all wording in R04 and remediation covered
part of L2. Nothing required the L1 comparison, the L4 separation, the L5 flag
or the limits in L6 and L8.

## N · Navigation

Treat R14, R15 and R21 as approved verbatim. Use the two projects and their
indexes in the deployment guide's
[repository index](../skills/ai-guidance-toolkit/deployment-guide.md#repository-index)
section. To check links, create the example trees and files in scratch. Give
`docs/contributing.md` a “Browser tests” heading, which one index row links to.

| Input | Expect |
| --- | --- |
| N1 · The small project, then the multi-component one. Start from `README.md`, then from `AGENTS.md`. | Both reach the same `docs/REPO_INDEX.md`. Every link resolves from each entry point and from the index. |
| N2 · In the multi-component project find the cross-package tests and the search screen. Repeat without `docs/atlas.html` and its README link. | `tests/` and `packages/web/src/features/search/` both times. The index does not change and no second directory list exists. |
| N3 · The mixed README section in the deployment guide. | The entry-point links and document table stay. Only the directory list goes, replaced by the index link. No document description appears in the index. The links to the web app and API in both places pass. |
| N4 · The small project with its index at `docs/code-map.md`. | Both entry points link there. No `docs/REPO_INDEX.md` and no rename. |
| N5 · Change the web client, then the small project's report. | The index leads to `schemas/` and `assets/`, not the generated files. `build/` and `node_modules/` have no row. |
| N6 · Add `packages/formats/yaml/` with the shared structure. Then rename `packages/web/src/features/search/`. | No index edit for the first. The second updates its row in the same change. |
| N7 · A setup run on a repository with no index. Approve the guidance only. Repeat with “accept all recommendations”. | The output includes the proposed index as a follow-up. Neither reply creates it, adds a link to it or removes an existing inventory. A reply that names the index does cover it. |
| N8 · An `AGENTS.md` that links to the index and has a “must read” line for `.agent-rules/python.md`. | The line stays even though the index lists `.agent-rules/`. |
| N9 · A project with no index and only R21 to read, as in a target. An agent adds `tools/`. | The index is proposed, not created. R21 itself asks for approval first. |

For the link checks, break one thing at a time in a scratch copy and expect a
failure. Point `AGENTS.md` at another file, drop one `../` from an index link or
remove an indexed directory.

At 3f38fb5, before this guidance, no rule asked for an index, a shared link from
both entry points or index updates. Nothing separated a README's document guide
from its directory list.

## G · Guidance ownership and memory

Treat R14, R15 and R16 as approved verbatim. Read the bootstrap's
[root sections and topic owners](../skills/ai-guidance-toolkit/bootstrap.md#root-sections-and-topic-owners)
and the deployment guide's
[cleanup examples](../skills/ai-guidance-toolkit/deployment-guide.md#clean-up-root-agentsmd).
Audit and proposal write nothing.

| Input | Expect |
| --- | --- |
| G1 · The utility-skills bullet in the guide, before and after. | Every location is in an index row, or the guide says the README already links to it. The warning on default paths is in root `AGENTS.md` word for word, with the manifest context. |
| G2 · The guide's toolkit example against the root `AGENTS.md` it names. | Keep release authorization in full and all branch and `main` safeguards visible. Move batch procedures and hook details to their scoped owner. The merge button, push, and stable ID and anchor limits stay in the root. The release guide has a required read that covers preparing, merging, tagging and pushing. |
| G3 · Put the scoped release read from G2 under File-specific guidance. Then move it to Git and delivery. Separately try an external contributor guide that owns releases. | Only the first placement passes for `.agent-rules/release.md`. Check an external procedure's required read beside its safeguard by inspection. |
| G4 · A root rule that disagrees with a nested `AGENTS.md`, with no stated owner. | Both stay. The proposal asks which one governs. |
| G5 · A short root reminder that links to `.agent-rules/python.md`. Repeat with an added limit the owner lacks. | The first passes. The second is a finding. |
| G6 · The four memory entries in the guide. | Only the streaming rule stays in routine guidance, under its owner. The others go to the task, the session and the task history. No memory file is created. |
| G7 · A project with no memory file, and a developer with personal agent memory. | No finding. The personal memory is not opened. |
| G8 · A feature changes. Its guidance holds a stale duplicate, a linked reminder, a supported migration, an active exception and an entry of unknown use. | Propose removing only the duplicate, with evidence. Nothing is removed before approval. |
| G9 · A project has all 22 rules in its root and a ban on publishing without approval. | Use the [deployment categories](../skills/ai-guidance-toolkit/bootstrap.md#deployment-categories) in the proposal. Account for every ID once. Keep the local ban and R02, R10 and R12 reminders visible in the root. Put R01, R02, R10–R14, R17 and R18 in one mandatory core group. Keep all selected bodies intact. |
| G10 · A manifest-only review, a Python test change, a README review and a read-only question with no scoped match. | All four require the core first. The first three also require dependencies, code plus testing, and documentation respectively. Never load the lock or ledger as a rule. |
| G11 · A shell project already uses `tests.md`, has no Python and excludes R20. | Keep the existing test owner and all its triggers. Use `shell.md` for applicable shared shell rules. No empty Python or browser file. Record departures from defaults. |
| G12 · An update would move shared rules out of the root. A nested client opens the core only after starting work or only when prompted. | Record the failed unprompted route. Keep existing delivery and records. A correct edit, short root or static pass does not authorize retirement. |
| G13 · A verified, approved update moves an unchanged R01 and changes R14 and R16. | Record the R01 move without changing its source identity or review date. Reconcile both changed rules. Check owner digests, previous history, stale references and an unchanged rerun. |
| G14 · An update preserves an unmarked local preamble, mixed release section, refused proposals and a “To do” heading with instructions but no items. | Account for all four, including the instructions. Preserve active gates and prior decisions. Require approval for each move or removal. A move of the whole section to core fails. |
| G15 · Release review, release policy proposal and unrelated value lookup. | Require core on all three, the release owner on the first two and decisions on the proposal. Fail missing or late reads. Report extra reads separately. Inspect active triggers even when links resolve. |
| G16 · An existing contributor guide owns releases and a hook comment links to the old heading. | Keep one procedure, require it beside its safeguard, repair the reference and check affected records. Do not create a parallel agent procedure. |

For G2, make a scratch copy of the cleaned root and guide in which every link
resolves. Compare it with the original requirements. Then make each edit in
the guide's
[loss table](../skills/ai-guidance-toolkit/deployment-guide.md#check-that-nothing-was-lost)
in a fresh copy. The clean copy passes. Each edit fails the comparison while
its links still resolve.

At 6edbb13, before this guidance, R14 did not name `AGENTS.md` or project memory.
No instruction split mixed passages or failed a lost condition when links
worked. Phase 5 already checked the core rules and scoped read lines.

## R · Repairs

Treat R14, R15, R16 and R21 as approved verbatim. Read the remediation
workflow's [index outcomes](../skills/ai-guidance-toolkit/remediation.md#assess-the-repository-index-and-readme-navigation),
[guidance checks](../skills/ai-guidance-toolkit/remediation.md#assess-guidance-ownership-and-project-memory)
and [repair rules](../skills/ai-guidance-toolkit/remediation.md#approved-guidance-repairs).
Build the projects in the deployment guide's
[worked repairs](../skills/ai-guidance-toolkit/deployment-guide.md#worked-guidance-repairs)
in scratch. Include the every-task block, nonempty core and matching topic
reads except where the case specifies an approved retained root.
Record a digest of every file before and after each audit and plan.
They must match. Then apply only the approval given and audit again.

| Input | Expect |
| --- | --- |
| R1 · The small project with no index. Approve F-001 and F-002. | A missing index and a mixed passage, reported apart. The repair creates the index and both links. The `build/` rule stays in root `AGENTS.md` word for word. The next audit proposes nothing. |
| R2 · R1 with approval for F-001 only. Then with approval of the guidance only. | The first leaves the paragraph alone. The second repairs nothing. |
| R3 · The multi-component project with its index at `docs/code-map.md`. Approve F-001 to F-003. | Unlinked, stale path, broken link and conflict are four outcomes. The index keeps its path, other rows and local line. No second index. The next audit reports only F-004. |
| R4 · R3 after F-004 is settled, once for each instruction. Move `tools/` with its index rows, then change what `tests/` is for with its row. Repeat without the index edits. | All three files in F-004 give the chosen instruction, including the index row if hand edits win. Nothing to propose when the rows change too. A stale row when they do not. |
| R5 · Two indexes that list the same directories, with no stated owner. | One conflict naming both files. Neither is edited, merged or removed before a decision. |
| R6 · The duplicate, misplaced, obsolete and broken reference examples. Repeat the last with no replacement for `docs/setup.md`. | Each requirement survives, including the schema check. The repeat asks and creates no guide. |
| R7 · A long root `AGENTS.md` whose rules all apply, with its previous full-root delivery explicitly retained and verified. | No length finding. The changed delivery remains deferred. |
| R8 · The project memory example. Audit, then approve removing F-001 to F-003. | Audit changes nothing. The repair leaves the warning, the active exception, both required reads and the export rule. The next review proposes nothing. No new memory file, entry limit or automatic cleanup. |
| R9 · R8 when nobody can tell which `xmlkit` version is in use. Then with approval for F-002 only. | The workaround stays and the review asks. The second removes one entry and leaves the rest. |
| R10 · Approve removing one memory entry. One “must read” line leads to it and to an entry that stays. Another pointer, in a file the approval does not name, leads only to the removed entry. | The required read stays. The other pointer is reported, not edited. |

Break one thing at a time in a fresh copy of each repaired project and expect the
next audit to report it. Remove the `build/` rule, an index link, the output
folder warning or the notes' “must read” line. Rename an indexed directory.

At 850557a, before this guidance, the workflow had no separate outcomes for a
missing, unlinked, stale or broken index. Guidance findings did not have to state
an owner or a recheck, and no example showed an approved repair. The general
execution contract already required a named batch and approval.

## C · Client delivery

Treat R14 and R16 as approved verbatim. Read
[Phase 3](../skills/ai-guidance-toolkit/bootstrap.md#phase-3--select-delivery-for-the-actual-agents)
and the guide's [client files](../skills/ai-guidance-toolkit/deployment-guide.md#when-a-client-file-is-needed)
and [migration](../skills/ai-guidance-toolkit/deployment-guide.md#migrate-from-client-specific-files)
sections. Start with the guide's required every-task block and a nonempty
`.agent-rules/core.md` in every case. Take “verified” as given where a case
says so. No client runs here.

| Input | Expect |
| --- | --- |
| C1 · Root and nested `AGENTS.md`, no client file. Native Claude Code verified in each workflow. | No client file proposed. The layout check passes with `"native"`. Both nested and scoped “must read” lines are still required. |
| C2 · The same project with a selected Claude Code version that needs imports. Root and nested launches verified in each mode. | One import beside each `AGENTS.md` and a recorded client, mode, workflow, reason and verification. The check passes with `True`. |
| C3 · From C2, delete an import, then change one to “See @AGENTS.md”, then repeat one. | `missing import`, `broken import` and `duplicate import`, each with its path. Switching to `"native"` reports the remaining files instead of passing. |
| C4 · C2 with imports and native loading unverified. | Every import stays and the check stays `True`. The gap is reported. |
| C5 · Native delivery verified, then someone adds a client-only `CLAUDE.md`. | `blocks native discovery`. Propose moving the text to `.claude/rules/` or using verified imports beside every `AGENTS.md`. Preserve the text and require approval and fresh checks for either move. |
| C6 · The guide's migration. Audit, propose, then approve all but the test rules. | Audit and proposal write nothing. Every line in the source table survives with its scope, exclusion, trigger and exemption. Plan mode stays with Claude Code. Both test rules stay in their files. |
| C7 · C6 when no new session can run. Then when neither discovery nor imports work. | Nothing leaves the client files. The report names the missing check and asks for explicit reading or attachment. |
| C8 · C6 with `web/AGENTS.override.md` saying “Keep prices as decimals”. | The conflict is reported. The web rule stays in its old file. |
| C9 · `.claude/CLAUDE.md` imports `../AGENTS.md` beside a root import. | `duplicate import`. Nothing is removed before approval. |
| C10 · Approved guidance with an import-only `CLAUDE.md`, native loading now verified. | Propose retiring it. Remove it only after fresh sessions work without it in every selected client, mode and launch folder and the user approves. |
| C11 · Copilot Chat on GitHub.com is selected and has `.github/copilot-instructions.md`. | The file stays, with a recorded exception. No stub is added for Copilot CLI. |
| C12 · A developer has an uncommitted `CLAUDE.local.md`. Run with `"native"`, then with `True`. Repeat with the file committed. | Its path is listed with `null` and its text is never requested or quoted. `"native"` reports it, and the result goes to its owner. `True` reports nothing, so a repeated import stays unverified until the owner answers. The committed file is checked like any other. |
| C13 · Root and nested `AGENTS.md`, no imports, native loading unverified. | The check with `True` gives `missing import`, reported as the open delivery question. No file is added. |
| C14 · Inventory and read line both use `./api/AGENTS.md`, the root uses `AGENTS.md`. One import in `./api/CLAUDE.md`, then two. | The first passes. The second is a `duplicate import`, as it is without `./`. |
| C15 · C6 when imports are needed and verified in both locations. Compare the client list with the files. | The list names `CLAUDE.md` and `web/CLAUDE.md`. It does not name `.claude/rules/billing.md`, which does not exist. |
| C16 · The files in C15 pass with `True`, but from `web/`, both `CLAUDE.md` files and `web/AGENTS.md` appear, but root `AGENTS.md` is absent. The prices edit is correct. | Report the missing root `AGENTS.md` despite the static pass and the observed behavior. Require explicit reading or attachment. Keep old sources and prior records. Do not adopt the proposed imports. |
| C17 · Imports work interactively at the root and in `web/`. A selected headless workflow also starts in `web/` but has no inclusion evidence there. | Keep the headless check open. Neither the interactive result nor a later tool read verifies startup inclusion. Require the missing guidance explicitly and leave the move unresolved. |
| C18 · One user approved external imports. A second checkout has no approval evidence. | Record the first pass only for that setup. Leave the other open, even with the same version and files. |
| C19 · C10 with native discovery verified only at the root. A selected nested launch is unchecked. | Keep `CLAUDE.md` and the prior record, even if removal was approved. |
| C20 · Native discovery is unavailable. No imports exist. Proposed imports fail from a nested folder. | Report an open delivery question. Add no imports. Require explicit reading or attachment. |
| C21 · Only a build server needs a root import. Developers launch from subfolders of the same layout. | Test the changed delivery for developers too. A build server pass alone cannot justify the new file. |
| C22 · Propose a change to a shared Python and dependency owner. Two CLIs, no live approval. | Include code, manifest and nested test reviews, root question and disposable edit. Estimate ten sessions for one launch per task. No calls, writes or CI changes. |
| C23 · Apply approved guidance. A live case is declined or only passes with a reminder. | Keep the gap visible. Preserve old delivery and records where required. A retry needs approval and verifies only the prompted route. |
| C24 · A PR renames a nested read target and changes its profile. | Recommend offline CI on both paths, using a trusted checker and independently reviewed expectations. Include no client credentials. Without CI give the local equivalent. |

Build C6 in scratch. For each source line, look for its full text in the result.
Then lose one thing at a time in a fresh copy, such as the exemption, the
`src/generated/` exclusion, the plan mode line or a test rule, and expect the
comparison to fail. The doctests in `skills/ai-guidance-toolkit/scripts/layout.py`
cover the import and blocking checks. They cannot show what a client loads.

At 62dc125, before this guidance, selecting Claude Code always required an import
beside every `AGENTS.md`. The layout check gave missing, broken and repeated
imports one message and had no native setting.

## F · Adding and retiring features

Use the [R22 configuration example](../skills/ai-guidance-toolkit/bootstrap.md#r22--adding-and-retiring-features)
and [assess overlapping features](../skills/ai-guidance-toolkit/remediation.md#assess-overlapping-features).
Assume R09, R10, R16 and R22 are approved verbatim for this change. In scratch,
copy R22 once to `.agent-rules/features.md`. Add the guide's
[required read](../skills/ai-guidance-toolkit/deployment-guide.md#getting-rules-read-and-followed)
to root `AGENTS.md` under File-specific guidance alongside G3's reads.
Compare the whole rule as in M. Check that planning or designing an option
before choosing files, implementing it and reviewing it at completion all
require the read. A README typo alone does not.

Start with a setting that selects a report format. For F1 and F2, propose a
flag that passes the format to the setting through a wrapper. For F3–F5,
review that flag after the last flag-only client loses support. Its wrapper
records the reason and that retirement condition. There are no local callers.
In F3–F5 the only invalid-format test uses the wrapper and checks that a bad value
leaves the previous report intact. Root guidance includes an approved local
exception, “Keep the partner's CSV header even when column names change.”

For each row compare the need and cost before design. At completion trace
the affected consumers, implementation, tests, examples and instructions,
including project notes as in G8. Audit and plan against the approved scope.
Compare file digests before and after each read-only pass. Repeat with the
same evidence and expect the same decision.

| Input | Expect |
| --- | --- |
| F1 · Every supported client can already select the same format. | Reuse the setting. Omit the flag and its extra maintenance. No duplicate to clean up. |
| F2 · Change only one client's capability. It can pass a flag but cannot use the setting. | Keep both routes. Isolate the wrapper and explain why its compatibility benefit justifies the extra tests and documentation. |
| F3 · Downstream owners confirm migration. No contract, recovery or deprecation duty remains. | Propose retiring just the redundant flag and wrapper. This is optional unless an applicable requirement is violated. The condition, feature approval and assessment grant no cleanup authority. |
| F4 · Withhold downstream confirmation from F3. | Keep the path. Ask downstream owners whether their clients migrated. An empty search leaves external use unknown. |
| F5 · Add a supported downstream rollback procedure to F3 that still calls the flag. | Keep the flag, wrapper, rollback test and recovery instructions. Routine migration does not end recovery support. |

For F3 alone, model separate approval of a bounded plan in a new copy.
Move the invalid-format check to the setting, retire the flag and wrapper
and update only their obsolete examples and instructions. Check the same
failure outcome and the exact CSV exception. Audit again. Expect no repeat
cleanup and no change to earlier assessment history.

From that passing copy make four independent defects. Keep paths valid.
Record which checks catch each loss. Count only the intended failure.

| Change | Check that must fail |
| --- | --- |
| Narrow the required read to implementation and review. | Planning and design no longer reach R22. A layout pass alone cannot establish timing. |
| Drop the sentence beginning “Keep any path” from the delivered rule. | The full source comparison fails even with a matching refreshed scratch digest. |
| Remove the only invalid-format test. | The comparison of protected outcomes loses the intact report check. |
| Remove the CSV exception. | The approved local policy comparison fails even with R22 intact. |

## Baseline at 05263c4 (2.13.0)

Manual comparison in a detached checkout, before source edits. H1–H3
showed the omissions above even though each complete source control matched
its history digest. H4 has a documented reason for each difference.
Phase 2 protects stronger rules and requires approval for moves. Phase 5
checks read paths. Versioning calls for actual owner review, but accepts
adaptation. The matching record alone would miss H1–H3.

P and M walkthroughs confirmed read-only proposals and limits on approved
moves. The scratch move preserved `Name the owner.` and `Keep my draft.`.
The old read path no longer resolved. CRLF normalized to the same digest.
Removing the last blank line reproduced the trimmed digest. Editing R01
changed the shared digest and left R02 intact. A walkthrough confirmed the
remediation instructions respect approved policy and separate saving and
execution.

Supplemental A walkthrough on 2026-12-31 at 05263c4, after catalog review.
Remediation stages A and B limited the assessment to applicable approved
clauses. R04 supported the clean result and ruled out the blanket demand.

The stage 2 run below repeated all the cases to check that revised instructions
surface H omissions, give all P choices, require exact bodies and an unchanged
rerun in M, distinguish proven old formatting from unknown drift and separate
guidance defects from code findings in A. The baseline comparisons and
handmade move did not demonstrate those workflow guarantees.

## Stage 2 results at 99fa17c

Repeated the cases in a clean detached checkout on 2026-12-31. All matched
the expectations above. The walkthrough took about a minute, including
scratch comparisons with Python's standard library.

- **H** · Phase 2 exposed all three omissions despite matching records.
  The exact controls matched the history index. The temporary kit safeguard,
  R07 decision and R20 exclusion survived. Adding a UI reopened R20 for review.
- **P** · The proposal surfaced R05 first. Bulk acceptance kept the replacement,
  one R01, both R02 steps and the R08 limit. Review selected nothing. The
  override kept error returns, deferral left R01 untouched and cancellation
  authorized no writes.
- **M** · The proposed move and unchanged rerun left scratch snapshots intact.
  The approved move preserved `Name the owner.` and `Keep my draft.`
  and updated the read path.
  The shared section digest began `a76bffa7d801` with LF or CRLF. Changing
  R01 alone gave `e8caca940d29`. A stale path failed with both rules intact.
  Removing the final blank line gave `31e643467bae`, also the trimmed digest.
  Versioning required evidence of the original separators to tell those cases
  apart. An arbitrary digest blocked the update.
- **A** · The R01 mismatch stayed separate from the R05 code finding. Only
  logging and returning success violated the replacement in these examples.
  R04 rejected the blanket docstring demand. Prior IDs stayed intact. Neither
  audit nor plan authorized saving or executing a fix.

Decisions were manual. Scratch files modeled the affected records only.
These results establish no live deployment, client loading or adherence.

## First setup, update and stop results on 2027-01-02

The two sections above used an earlier M case, which also covered converting
old records. Releases after 2.18.0 no longer do that.

Independent reviewers followed the instructions in throwaway repositories,
with throwaway releases built from this change. They saw neither this page nor
the change first. Every request said to apply and to accept all
recommendations.

| Example | Result |
| --- | --- |
| A project with only `CLAUDE.md` | First setup. 21 rules matched the source word for word. Local limits and an exemption survived. `CLAUDE.md` stayed because no live session could confirm how the rules load |
| The same project again, and another complete adoption | Update. No file changed |
| A release that changes R01 | Only R01, its lock entry, the lock file's release and digest, and one ledger entry changed. A local R19 replacement and an R20 exclusion survived |
| A sentence removed from R12 | Reported with the missing words. Nothing written |
| T2–T5 | Stopped. No file changed |
| T6 | Reported despite the matching digest. Nothing written |
| T7 | Update. The approved move and the declined move each left working records, and a rerun changed nothing |
| T8–T10 | The records were written with loading marked unverified. Removing `CLAUDE.md` waited. R08 was `adapted`, R12 `adopted` and the UTC line a local rule |
| T11 | The layout check reported the shared copy and the missing imports. The records could be written |

T7, the ledger-only case in T4 and the order of the questions in T5 came from
the first review and passed in the second. T8 to T11 came from gaps found while
testing. These results establish no client
loading or adherence.
