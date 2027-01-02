# AI Guidance Toolkit — changelog

**Author:** Aneez Bashorun.

The release history of AI Guidance Toolkit (`ai-guidance-toolkit`), newest
first. Each release is the annotated tag `vX.Y.Z` in the toolkit's repository.
[release.json](release.json) declares the current release and its rule and
component revisions; [versioning.md](versioning.md) owns the revision
conventions and the reconciliation procedure. An entry is final once its
release is merged into `main`.

Releases up to 1.1.0 recorded this history in versioning.md and also preserved
a source archive and SHA-256 inventory under `releases/<version>/` in their
tagged commit. Their entries list those pinned digests with the tag and commit,
so a ledger reference that names a digest can be matched to its tag.

## 2.19.1 — 2027-01-02 — opening paragraphs and release file corrections

- The layout checker now requires a blank line between the reminder and the core
  read in root `AGENTS.md`. R16 already asks for two paragraphs. The checker used
  to accept them run together. The bootstrap and deployment guide say so too.
- versioning.md names the root LICENSE among a release's files. Both it and
  SKILL.md explain that the CHECKSUMS digest covers the skill folder.
- SKILL.md no longer lists maintainer files by name. The README links to the
  toolkit's own `AGENTS.md` and tests guide.
- Corrections only. No rule text, rule or component revision, or lock schema
  changes. Adopters need no update unless the checker reports `invalid opening
  reminder`. If the separator is missing, add a blank line. For a tracked
  setup, refresh the affected section digest and record the edit in the ledger.

## 2.19.0 — 2027-01-02 — first setup, update or stop

- Bootstrap revision 21, versioning revision 7 and skill revision 6 pick one
  path for every run: a first setup, an update or a stop. An update needs a
  complete lock file and ledger from release 2.14.0 or later, wherever they are
  kept. Missing, damaged, competing or older records stop the run. Nothing is
  written, even in apply mode with every recommendation accepted.
- The steps that converted rules shortened or reworded before 2.14.0 are
  retired. Release 2.18.0 is the last one that has them. The check for an older
  way of computing digests and the advice to reassess everything once after
  converting went with them. A digest in the old style now shows as a mismatch
  that needs a decision.
- Records no longer wait for live client sessions when a change only adds rules
  or edits them in place. The ledger says which clients are unverified. Moving
  or removing guidance still needs the live check first.
- An existing `CLAUDE.md` can keep Claude Code from finding `AGENTS.md`. When a
  client file like that stays, the run proposes one line in it that requires
  reading `AGENTS.md`.
- A short test separates an `adapted` rule from a separate local rule. Existing
  lock entries do not need to change.
- Remediation revision 9 and deployment guide revision 15 follow these changes.
  The README links to the repository index. Client and installation notes were
  rechecked against their official sources on 2027-01-02.
- No rule text or rule revision changes, and no lock schema change. Adopters on
  2.14.0 to 2.18.0 can update directly. Adopters with older records should
  convert with 2.18.0 first. Loading of the new line in a client file is
  untested in live sessions.

## 2.18.0 — 2027-01-01 — visible read reminder and whole-root review

- R16 revision 7 requires a verbatim reminder before the unconditional core
  read in root `AGENTS.md`. A link alone cannot show that an agent opened
  the file or inspected related code and documents.
- Bootstrap revision 20 and deployment guide revision 14 review every local
  section during setup and updates. Keep immediate safeguards visible.
  Give procedures and prior decisions specific read triggers. Reuse existing
  owners and check for lost conditions, duplicates and stale references.
  The layout checker now checks the reminder and its position. The maintainer
  reference in versioning was clarified without changing that workflow.
- The same workflow revisions add a verification plan for setup and updates.
  Select affected cases and estimate sessions before asking for live approval.
  Recommend offline CI checks for guidance changes. No new installation,
  automatic model calls or CI changes are required.
- Existing adopters should reconcile R16, including any local reminder, and
  verify the opening block and matching reads. Preserve stronger wording and
  obtain approval before moving or removing existing instructions. A passing
  layout check cannot prove client adherence. No lock schema change.

## 2.17.0 — 2027-01-01 — required core reads and deployment categories

- R14 revision 4 and R16 revision 6 separate the complete rules for every
  task from the root entry point. Keep critical safeguards, approval limits
  and safety reminders visible in `AGENTS.md`. Require a full read of
  `.agent-rules/core.md` before any work, then every matching scoped file.
- Bootstrap revision 19 and deployment guide revision 13 give the default
  categories, owners and triggers. Check discovery and complete reads in each
  selected mode from root and nested folders. A Claude import that works at
  the root can miss that root on a nested launch. Prior trials do not verify
  the new core read. The layout checker now checks the unconditional read.
- Existing adopters should compare both changed rules, propose each move
  and verify the new delivery in a disposable copy before retirement. If a
  required read fails, keep the previous delivery and affected records.
  With approval, verify a retained root separately and defer the affected
  updates. No lock schema change or automatic file move.

## 2.16.0 — 2026-12-31 — adding and retiring features

- [R22](bootstrap.md#r22--adding-and-retiring-features) revision 1 asks what
  users still need before adding a feature, option or parallel workflow.
  Weigh upkeep against reuse and explain why overlapping paths must coexist.
  Record when a temporary path can be reconsidered. At completion, check what
  the change replaces and who still depends on it. Keep supported paths and
  those whose use is uncertain.
- Bootstrap revision 18 and deployment guide revision 12 show how to deliver
  R22 in one scoped file. The required read in root `AGENTS.md` covers
  planning before file selection, design, implementation and review.
- Remediation revision 8 distinguishes a supported alternative, unknown use
  and confirmed redundancy. An assessment can propose cleanup. Removing
  anything still requires separate authority.
- Existing rules and record formats remain compatible. No rule retires.
  On update, review R22 for applicability. If adopted, compare the complete
  rule and verify the required read before updating adoption records.
  Preserve distinct tests, recovery paths and approved local exceptions.
- Client and installation notes were rechecked against their official
  sources on 2026-12-31. Client loading and adherence for R22 remain untested.

## 2.15.0 — 2026-12-31 — repository index and one shared agent entry point

- R21 revision 2 adds one Markdown index of the directories, by default
  `docs/REPO_INDEX.md`, linked from root `README.md` and root `AGENTS.md`.
  Reuse an equivalent index. Creating a missing one needs approval. The rule
  also covers grouping at every depth and agent skill folders, where only
  `SKILL.md` is required.
- R14 revision 3 applies single ownership to `AGENTS.md` files and to memory
  files the repository maintains for agents. R15 revision 4 keeps the README's
  guide to documents and moves only a detailed directory list to the index.
- R16 revision 5 makes root `AGENTS.md` the one shared entry point by default.
  Selecting Claude Code no longer requires a `CLAUDE.md` import. Add or keep a
  client file only for a recorded need. The rule also separates required reads
  from optional links and sets what belongs in project memory.
- Bootstrap revision 17 chooses between native discovery and imports from
  evidence, proposes index work as a separate follow-up and compares moved
  guidance with its source. Remediation revision 7 adds checks for directory
  organization, the index, guidance ownership, project memory and skill
  folders, with rules for approved repairs. Deployment guide revision 11 adds
  worked examples, including a migration from client-specific files.
- `scripts/layout.py` takes `claude="native"` for verified native discovery.
  `True` still requires an import beside every `AGENTS.md`. It now also detects
  a second import written another way or placed in another file. Missing,
  broken and duplicate imports have separate messages. When Claude Code is
  not selected, `False` skips both import and native discovery checks. Any
  other `claude` value, such as `None`, raises an error. `skill_dirs` checks
  confirmed skill folders.
- The client notes were rechecked against their official sources on 2026-12-31.
  Native `AGENTS.md` loading in Claude Code comes from its documentation. It was
  not tested for this release.
- All rule IDs and record formats remain compatible and no rules retire.
  Existing `CLAUDE.md` imports stay valid. Keep them, with `claude=True`, until
  new sessions show native loading works and their removal is approved. In
  tracked repositories, reconcile R14, R15, R16 and R21, and record the reason
  for each client file that stays. Creating an index, moving files and cleaning
  up guidance each need their own approval.

## 2.14.0 — 2026-12-31 — preserve complete rules during adoption and updates

- A matching section digest can hide omissions in an earlier adaptation.
  Bootstrap revision 16 and skill launcher revision 5 compare existing
  guidance with the source before edits. Copy each selected rule verbatim
  into one shared owner. Keep local additions separate and deliver only
  the approved replacement where it applies.
- Deployment guide revision 10 shows how to review differences in one
  proposal. For an existing adoption, start in propose mode. Preserve
  stronger local requirements and prior decisions. Get explicit approval
  for moves and replacements before applying changes.
- Versioning revision 6 checks each rule against its exact source text,
  even when several rules share a section. Verify wording and read paths
  before updating the lock and ledger. Remediation revision 6 reports
  delivery errors separately from code findings. After migration, consider
  a full reassessment. Saving it and applying fixes need separate approval.
- R01, R02, R03, R15 and R18 have editorial changes only. Earlier wording
  remains available by digest. All rule IDs and revisions stay unchanged,
  no rules retire and existing lock files and ledgers remain compatible.

## 2.13.0 — 2026-12-30 — repository layout and navigation

- R21 revision 1 gives readers a route from the root README to source,
  tests, project guides and agent instructions. Keep project guides in
  `docs/` and use `docs/ROADMAP.md` when a roadmap exists. Preserve paths
  required by tools and document how to verify exceptions.
- Bootstrap revision 15 applies R21 to layout proposals and file placement.
  Deployment guide revision 9 shows two example repositories and separates
  path and link checks from decisions about which component owns a file.
- Existing rule IDs and record formats remain compatible. No rules retire.
  Review R21 against local conventions and reconcile approved guidance in
  tracked repositories. Get separate approval before moving files.

## 2.12.0 — 2026-12-30 — purposeful tests and complete bug fixes

- R09 revision 4 asks what protection a test adds. Skip redundant cases,
  extend a test when failures stay clear and separate cases when their setup
  or outcomes make failures hard to identify. A cosmetic comment alone needs
  no new test. Check related inputs and paths so a fix covers every confirmed
  instance in scope. At handoff, identify unfinished tests, next steps and
  tests left unrun with reasons.
- R10 revision 4 requires evidence that a regression test catches the defect
  before the fix and passes afterward. Use a disposable copy for reconstruction.
  If reproduction is unsafe or infeasible, explain why and give other evidence.
  Before merge, review the tests touched, explain how consolidation preserved
  coverage and keep cases whose coverage is uncertain.
- All rule IDs and record formats remain compatible. No rules retire and no
  component revisions change. The bootstrap workflow stays at revision 14.
  Review R09 and R10 against local test guidance and reconcile approved
  changes in tracked repositories. No repository-wide cleanup is required.

## 2.11.0 — 2026-12-30 — one shared layout for repository guidance

- R16 revision 4 puts critical rules in root `AGENTS.md`. Each shared detail
  has one owner in `.agent-rules/` or a folder's own `AGENTS.md`. The root
  tells agents exactly when to read each file. This makes guidance visible
  across clients without keeping copies in client rules folders.
- Bootstrap revision 14 confirms the clients and modes, plans the layout for
  every adoption and requires approval for each move. Claude Code gets a
  sibling `CLAUDE.md` import at each level. Phase 5 checks read instructions,
  pointers, copies and tracked owners. An optional Python example checks a
  supplied inventory. The launcher links to it and stays at revision 4.
- Versioning revision 5 places the tracked lock and ledger beside
  `maintenance.md` in `.agent-rules/ai-guidance/`. Only maintenance gets a
  read instruction. Remediation revision 5 checks old and new record locations
  and preserves assessment history. Bootstrap audit and propose never write
  files. Saving an assessment record requires separate approval during apply
  or a standalone assessment.
- Deployment guide revision 8 covers migration, adding clients, testing
  delivery and the limits of the [client trials](deployment-guide.md#agent-selection-and-evidence).
  It updates Copilot CLI invocation and global removal instructions. The
  README summarizes the layout and approval steps.
- The lock schema and rule IDs stay unchanged. Moving a rule alone preserves
  its reviewed source revision. Older releases may miss relocated records.
  Moving detail out of client folders gives up their automatic path matching.
- Start with `MODE=propose` to reconcile R16 and review each move, including
  local exceptions and scope. Before retiring old delivery paths, verify the
  replacement in fresh sessions in a disposable checkout. Keep the original
  source and prior adoption for declined, disputed or unverified moves. Use
  a release that understands the new paths for subsequent updates.

## 2.10.0 — 2026-12-22 — shared repository rules across harnesses

- R16 revision 3 keeps critical decisions inline and requires an explicit read
  of the canonical detail before work when automatic scoping is absent or
  unverified.
- Bootstrap revision 13 offers a shared `AGENTS.md` for Claude Code, Codex and
  Copilot CLI, with optional shared path matching and a sync procedure for
  client-specific copies. Migration preserves local variations and effective
  scope. Fresh-session checks verify replacement delivery in a disposable
  checkout before obsolete copies are removed.
- Deployment guide revision 7 links to the shared option, adds OpenCode and
  Gemini CLI discovery examples, and refreshes the client references, including
  the Grok Build Agents Window and the Copilot harness in VS Code.
- Target action: use propose mode to assess the shared option and reconcile
  existing guidance. The lock format and current approvals still apply. The
  disposable `utility-skills` pilot passed in Codex and Copilot CLI. The Claude
  Code behavioral check is pending in TASK-33.

## 2.9.0 — 2026-12-18 — minor release: the README as entrance

- Rule revision 3:
  - R15: the README is the repository's entrance, not its manual. It holds
    what a first-time reader needs to decide whether the repository is for
    them and to run it once, and links to the owning document for every
    other detail. Outside the quick start, a README summary names and links
    its owner (R14). A README that is the only document stays the owner; a
    topic is split out only when it gains a distinct reader or a second
    document needs to link to it. A fact stated in both the README and
    another document is the signal to check.
- Component revision 6: deployment guide. It moves from the repository's
  README to [deployment-guide.md](deployment-guide.md) in the skill folder,
  so installed copies now carry it. It owns installing, running without skill
  support, the setting combinations, what a run generates, the ranked
  deployment options and the checked client sources. Its summaries of
  versioning.md, remediation.md and the bootstrap are shorter and link those
  owners. The README keeps what the kit is, who it is for, a quick start, a
  map of where things live, the rule list and the license.
- SKILL.md notes that the deployment guide is for people, not for runs; the
  skill launcher keeps revision 4. The bootstrap keeps revision 12: only
  R15's text changed in it.
- Rationale: READMEs grow by piling up component setup, flags, edge cases and
  publishing steps until they read like manuals that restate facts with a
  proper home elsewhere. R14 and R15 pointed the right way but gave no test
  for what the README itself should hold. The kit's own README (609 lines)
  failed the new test and was split accordingly.
- The client notes and skill-packaging details were rechecked against their
  official sources on 2026-12-18 and none changed, except Cursor's: its
  documentation URLs still redirect to another domain, which was not followed,
  so the Cursor notes keep their 2026-11-16 check date. The `skills` command
  notes stay pinned to its version 1.7.4.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are
  unchanged. The new file is listed in CHECKSUMS.
- Target action: reconcile R15 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure); no other
  action is needed.
- Install action: reinstall at v2.9.0 with the `skills` command, or check out
  v2.9.0 in a git install.

## 2.8.0 — 2026-12-11 — minor release: comments, docstrings and lean documents

- Rule revision 6:
  - R04: private functions get a docstring only when the purpose or
    constraints are not obvious from the name and signature; public ones
    still always get one. Whenever behavior, a signature or a contract
    changes, its docstring and every document describing it are updated in
    the same change; a stale docstring is a defect. A new paragraph bans
    comments that narrate what code does: an inline comment is kept only for
    a reason neither the code nor a docstring can show, such as a cited
    workaround, and narrating comments are removed from code the task
    changes. Tool directives such as `# noqa` are not prose comments.
- Rule revision 2:
  - R14: documents describe current behavior. A fix, improvement, refactor or
    cleanup adds no "previously" or "before X" notes, completion notes or new
    references to finished plans; history belongs in the changelog or history
    document, otherwise in version control. Supported setups and their limits,
    and migration, deprecation or recovery steps, stay.
  - R15: no documents nobody asked for, such as task summaries,
    implementation notes or change reports; the handoff goes in the reply
    (R18). Documents stay on their purpose and use plain language, keeping
    technical terms but explaining them on first use; setup and beginner
    documents give ordered steps that say what each does and how to tell it
    worked.
- Rule revision 3:
  - R18: the diff review's documentation-drift check names docstrings and
    documents describing changed code.
- Component revision 12: bootstrap. The core layer adds a one-line reminder
  to update docstrings and documents in the same change as the code they
  describe (R04, R14), so it is always loaded.
- Rationale: agents were observed adding narrating comment blocks, leaving
  docstrings stale, writing change history into current documentation and
  creating unrequested summary files. R04, R14, R15 and R18 already pointed
  the right way, but too softly to stop these habits.
- The remediation workflow keeps revision 4 and the deployment guide (README)
  revision 5; its rule table adds the new coverage to the R01–R04, R14–R16
  and R17–R18 rows. The client notes and skill-packaging details were
  rechecked against their official sources on 2026-12-11 and none changed,
  except Cursor's: its documentation URLs now redirect to another domain,
  which was not followed, so the Cursor notes keep their 2026-11-16 check
  date. The `skills` command notes stay pinned to its version 1.7.4.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: reconcile R04, R14, R15 and R18 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure); targets
  get the new core-layer reminder on their next run.
- Install action: reinstall at v2.8.0 with the `skills` command, or check out
  v2.8.0 in a git install.

## 2.7.0 — 2026-11-16 — minor release: readable code in R03

- Rule revision 3:
  - R03: in code a task writes or changes, prefer plain, linear control flow
    over deep nesting, dense one-liners or indirection a reader must trace;
    choose new names that state what the code does, within the project's
    naming conventions (R01, R04); and avoid side effects a caller would not
    expect from the name. Existing code is not renamed or restructured for
    this; that stays a follow-up under R02.
- Component revision 11: bootstrap. Phase 3 Antigravity row: only active
  global and `always_on` rules share the 20,000-token budget, and beyond it
  the largest files are demoted to pointers the agent reads on demand. The
  note previously said all rules share the budget.
- Rationale: R03 and R04 covered simplicity of design (no speculative
  abstractions, cautious reuse, focused responsibilities, no runtime-built
  names or re-export chains) but not readability inside a function or names
  that say what code does. The Antigravity correction came from this
  release's recheck of the client notes.
- The remediation workflow keeps revision 4 and the deployment guide (README)
  revision 5; its rule table adds "readable control flow and names" to the
  R01–R04 row. The client notes and skill-packaging details were rechecked
  against their official sources on 2026-11-16; apart from the Antigravity
  correction above, none changed. The `skills` command notes stay pinned to
  its version 1.7.4.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: reconcile R03 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure). Targets
  that deliver Antigravity rules get the corrected budget note on their next
  run.
- Install action: reinstall at v2.7.0 with the `skills` command, or check out
  v2.7.0 in a git install.

## 2.6.0 — 2026-11-15 — minor release: final check of guidance against evidence

- Component revision 10: bootstrap. Phase 5 adds a line-by-line check of the
  proposed or applied guidance text against the Phase 1 evidence, in propose
  mode too, before the run reports. Each command the guidance tells agents to
  run must be declared by the repository, or else be marked as inferred or
  turned into a question; the check gives example wording for an inferred
  `pytest`. A module the layout proposal would split or move must not be named
  as an owner to reuse. The text is corrected before the run reports that no
  commands were invented.
- Rationale: in the 2.5.0 post-release check, Claude Code wrote the concrete
  layout proposal 2.5.0 asked for, but its proposed CLAUDE.md still said "Run
  `pytest` from the repository root" and "Reuse existing helpers in
  `utils.py`", although its own R11 row marked pytest as inferred and its
  layout proposal removed `utils.py`. Its validation step then reported no
  invented commands. The 2.5.0 instruction sits in Phase 2, before the
  guidance is written; this check runs on the written text.
- All rules keep their texts and revisions. The remediation workflow keeps
  revision 4 and the deployment guide (README) revision 5. The client notes
  were rechecked against their official sources on 2026-11-15 for 2.5.0 and
  this release does not change them.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: none required; the next run applies it.
- Install action: reinstall at v2.6.0 with the `skills` command, or check out
  v2.6.0 in a git install.

## 2.5.0 — 2026-11-15 — minor release: guidance follows the run's own evidence

- Component revision 9: bootstrap. Two Phase 2 changes:
  - Where Phase 1 classed the layout as early or absent, the run writes the
    layout proposal (R04) itself in its output, as a follow-up, not only a
    note that one is needed: the target modules and their responsibilities,
    where tests, configuration and documentation live, and which files would
    move, naming catch-all modules and misplaced code.
  - Proposed guidance keeps what the evidence found. A command the repository
    does not declare appears only marked as inferred or as a question for the
    user (R11), and a module the layout proposal would split or move is not
    described as an owner to reuse.
- Rationale: in the 2.4.0 post-release check on a young repository, both
  Claude Code and Codex flagged the catch-all `utils.py`, but neither wrote a
  concrete layout; each only noted that one was needed. Claude Code's proposed
  CLAUDE.md also said "run with `pytest` from the root" and "reuse `utils.py`
  helpers", while its own evidence table marked pytest as inferred and its
  follow-up flagged `utils.py`.
- Release level: a changed workflow is a minor release under the
  [revision conventions](versioning.md#source-identity-and-revision-conventions),
  though the change is small.
- All rules keep their texts and revisions; R04 and R11 mean what they did.
  The remediation workflow keeps revision 4 and the deployment guide (README)
  revision 5. The client notes were rechecked against their official sources
  on 2026-11-15 and none changed.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: none required; the next run applies it.
- Install action: reinstall at v2.5.0 with the `skills` command, or check out
  v2.5.0 in a git install.

## 2.4.0 — 2026-11-15 — minor release: layout proposal in the bootstrap run

- Rule revision 5:
  - R04: a catch-all module no longer counts as a consistent, deliberate part
    of a young layout. The layout proposal keeps consistent, deliberate parts
    "but not catch-all modules", so an existing `utils.py` or `common.py` is
    named among the files to move rather than preserved as an owner.
- Component revision 8: bootstrap.
  - Phase 2: if Phase 1 classed the layout as early or absent, the run
    includes a layout proposal (R04) among its follow-ups: the boundaries,
    where tests, configuration and documentation live, and which files would
    move, naming catch-all modules and misplaced code. If it classed the layout
    as established but disorganized, the run recommends a remediation run with
    `REMEDIATION=plan` instead. Moving files stays a separate, approved task.
  - Phase 3 Claude Code row: `paths` is the only frontmatter field Claude Code
    reads from a `.claude/rules` file, so generated rules add no others, such
    as `description`.
- Rationale: in the 2.3.0 post-release check on a young repository, Claude
  Code and Codex both classed the layout as early, but neither proposed a
  layout in the run's output nor flagged its existing catch-all `utils.py`;
  Claude Code called it the data-helper owner. Claude Code's generated rules
  also carried a `description` field that Claude Code ignores.
- The remediation workflow keeps revision 4, and the deployment guide (README)
  keeps revision 5. The client notes were rechecked against their official
  sources on 2026-11-15; apart from the Claude Code clarification above, none
  changed.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: reconcile R04 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure). Targets
  whose layout is early or absent get a layout proposal on their next run.
- Install action: reinstall at v2.4.0 with the `skills` command, or check out
  v2.4.0 in a git install.

## 2.3.0 — 2026-11-15 — minor release: repository organization and remediation after updates

- Rule revision 4:
  - R04: a new paragraph on organizing code. New code goes with the code it
    relates to, under specific names that a text search finds, and no
    catch-all modules such as `utils.py` are added where the project has none.
    Explicit imports and direct references are preferred over names built at
    runtime, wildcard imports or long re-export chains, unless the project's
    design relies on them. Where the layout is not yet established (the
    repository may already have files, structure and history, but its
    conventions are few, inconsistent or undocumented, and nothing outside it
    depends on its import paths), a deliberate layout is proposed before more
    code accumulates, with the reason for each choice. It is an R02 follow-up
    unless the task is to set up the layout. Consistent, deliberate parts are
    kept; moves are proposed in commits that change no file content, so
    version control can follow their history. Once approved, the layout is
    recorded in the owning guide and becomes the established convention.
    Imposing a layout by taste on an established repository is still excluded.
- Component revision 7: bootstrap.
  - Phase 1's Architecture row records how established the layout is and
    classes it as established and consistent, established but disorganized,
    early or absent, for the user to confirm. Unknown outside users count as
    established for public import paths.
  - Phase 2 proposes a short codebase orientation in the core layer: the main
    packages, entry points and where tests and configuration live, or a link
    to an existing architecture document, listing only what rarely changes.
    The layered delivery Core row adds keeping it current (R14).
  - Phase 5: when an update runs where an assessment record exists, the
    handoff names the assessed rules the update changed, added or excluded and
    recommends a targeted remediation rerun, without starting it.
- The remediation workflow keeps revision 4. Its three changes make explicit
  what the workflow already allowed, so assessment records stay comparable and
  reruns do not recommend a full reassessment:
  - Stage C: when disorganization spans much of the repository, a staged
    reorganization is a legitimate candidate, ranked like any other and
    delivered in reversible, behavior-preserving batches with compatibility
    re-exports and the project's deprecation convention (R04).
  - Rerun table: a rule adopted since the last run is assessed as new, and
    findings under a rule since excluded or retired are marked superseded,
    with the reason.
  - A resolved finding that changed content breaks again is reopened under its
    original ID.
- The deployment guide (README) keeps revision 5; its rule table adds the R04
  coverage above. The client notes were rechecked on 2026-11-15 for 2.2.0 and
  this release does not change them.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: reconcile R04 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure), and add
  the codebase orientation to the core layer where it helps, recording only
  what the reconciliation actually checked.
- Install action: reinstall at v2.3.0 with the `skills` command, or check out
  v2.3.0 in a git install.

## 2.2.0 — 2026-11-15 — minor release: proportionate browser end-to-end verification

- New rule R20, revision 1: proportionate browser end-to-end verification.
  - It applies only where the project serves a browser UI, a local
    environment starts cheaply with what the repository already defines (such
    as a dev-server command, Compose file or dev container), and the agent has
    a permitted browser tool. The kit stays Python-scoped: Python projects
    that serve a browser UI, such as Django, Flask or FastAPI with templates,
    or Streamlit.
  - A change that affects user-visible behavior is checked in a headless
    browser with the project's existing UI testing tool; a project without one
    gets one proposed under R02 and R08. One running environment serves the
    task, assertions on page state are preferred to screenshots, and
    screenshots are taken only when a visual check needs them and kept out of
    commits. An environment that would be slow, costly, or need external
    services or secrets is not started, and the check is reported as not run
    (R11).
  - Projects that keep end-to-end tests add or update a few for the critical
    journeys the change affects, alongside unit and integration tests (R09).
    Structural snapshots are preferred to pixel baselines, which are added
    only where the project already uses them or with approval. Stored
    snapshots follow R10, and cleanup follows R12.
- Component revision 6: bootstrap.
  - Phase 1's Validation row records the browser UI testing tool and how a
    local environment starts, with its startup cost.
  - Phase 2 records R20 as not applicable where the project serves no browser
    UI.
  - Layered delivery: R20 is file-scoped for end-to-end test files and
    task-triggered for changes to the user-visible behavior of a browser UI.
  - The client notes were rechecked against their official references on
    2026-11-15, with no corrections.
- The deployment guide (README) keeps revision 5: its rule table adds an R20
  row, and the agent-delivery and skill-packaging sources were rechecked on
  2026-11-15, with no corrections.
- All other rules and components keep their texts and revisions.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: adopt R20, or record it as not applicable where the project
  serves no browser UI, through the
  [reconciliation procedure](versioning.md#reconciliation-procedure),
  recording only what the reconciliation actually checked.
- Install action: reinstall at v2.2.0 with the `skills` command, or check out
  v2.2.0 in a git install.

## 2.1.1 — 2026-11-14 — patch release: VS Code link for `skills` installs and symlinked kit folders

- Corrects the deployment guide's install advice. A global install with
  `npx skills@1.7.4` puts the kit in `~/.agents/skills/` for every client the
  command treats as universal, GitHub Copilot included, and links Claude
  Code's `~/.claude/skills/` to it; it never writes `~/.copilot/skills/`.
  2.1.0 said that `-a github-copilot` installs to `~/.copilot/skills/` and
  advised VS Code users to rerun the command with it; neither holds. VS Code's
  Copilot agent reads only `~/.copilot/skills/`, so the README now has VS Code
  users link that folder to the installed copy, or copy it where symlinks are
  unavailable, and its removal step mentions that link.
- Component revision 5: deployment guide (README), for the install steps above.
- Component revision 4: skill (SKILL.md). The check for unlisted files now
  follows a symlinked kit folder when listing files, as in a Claude Code
  install made by the `skills` command, and treats an empty or failed listing
  as unverified. In the 2.1.0 post-release check, a listing of the symlink
  returned nothing and the run still reported the release as verified.
- All rules and other components keep their texts and revisions.
  Compatibility: patch.
- Install action: reinstall at v2.1.1 with the `skills` command, or check out
  v2.1.1 in a git install. VS Code users who installed with the `skills`
  command also run
  `mkdir -p ~/.copilot/skills && ln -s ~/.agents/skills/ai-guidance-toolkit ~/.copilot/skills/ai-guidance-toolkit`.
  Git installs that followed the 2.1.0 README already have this link.
- Target action: none.

## 2.1.0 — 2026-11-14 — minor release: follow-ups, weak structure, snapshots and cleanup

- Rule revision 3:
  - R02: a broader change found outside the agreed scope is noted, not
    started. The agreed task finishes first, and the change is raised at once
    only if it blocks completion. The handoff proposes it as a short follow-up;
    with approval it goes into the repository's existing backlog or issue
    tracker, linked to the task. No new to-do file or remote issue unless asked.
  - R04: where boundaries are absent, or an existing pattern demonstrably
    causes defects or blocks the task, new or changed code does not extend it:
    it gets a clear responsibility and boundary, following the closest
    consistent existing convention. Restructuring stays within agreed scope;
    larger structural fixes are proposed as R02 follow-ups with evidence of
    their cost. Imposing a layout by taste is still excluded.
  - R09: a project without a snapshot or golden-file convention gets one
    proposed under R02 before snapshot tests are added.
  - R10: an intentional feature change updates its stored outputs in the same
    change, and other failures are regressions. A new baseline is the
    reference only after review, baselines of removed behavior are deleted on
    purpose, and no update-all command runs without checking each diff.
- Rule revision 2:
  - R12: stop the processes and remove the containers, volumes, networks,
    browser profiles and temporary files you started or created for
    validation, confirm none remain, and remove only what you created.
- Component revision 5: bootstrap.
  - Phase 1's evidence table records absent boundaries or patterns with
    evidence of defects (Architecture) and any snapshot or golden-file
    convention (Validation).
  - Layered delivery names each client's task-triggered mechanism: Claude
    Code, a project skill in `.claude/skills/`; Codex, a skill in
    `.agents/skills/`; Copilot, a skill in `.github/skills/`; Cursor, a
    description-only `.mdc` rule; Antigravity, a `model_decision` rule. The
    Phase 3 Claude Code row adds that a `.claude/rules/` file without `paths`
    loads at launch, so it belongs to the core layer.
  - The Copilot row: `.github/skills/` works in VS Code's Copilot agent and
    Copilot CLI, and Copilot CLI also reads `.claude/skills/` and
    `.agents/skills/`. Path-specific instructions are unsupported in
    GitHub.com chat and in VS Code and Visual Studio code review.
  - The client notes were rechecked against their official references on
    2026-11-14.
- Component revision 3: skill (SKILL.md). The checksum method lists every file
  in the kit folder, including subfolders, to find unlisted ones; a top-level
  listing missed files in `agents/`.
- Component revision 4: deployment guide (README). VS Code's Copilot agent
  reads personal skills only from `~/.copilot/skills/`, so the git install adds
  a third link there, the client table separates Copilot CLI from VS Code, and
  the `skills` command example adds `-a github-copilot`, which installs to that
  folder. The rule table covers the changes above, and the agent-delivery and
  skill-packaging sources were rechecked on 2026-11-14.
- All other rules and components keep their revisions; R16 is unchanged.
  Compatibility: minor; the layout, lock file and ledger formats are unchanged.
- Target action: reconcile R02, R04, R09, R10 and R12 through the
  [reconciliation procedure](versioning.md#reconciliation-procedure),
  recording only what the reconciliation actually checked.
- Install action: VS Code users who installed with git add the
  `~/.copilot/skills` link; users of the `skills` command rerun it with
  `-a github-copilot`.

## 2.0.0 — 2026-11-14 — major release: package-style distribution

- Moves the skill into `skills/ai-guidance-toolkit/`. The skill folder,
  README.md and LICENSE are the release content; an installed copy is the skill
  folder alone. `.gitattributes` keeps its files byte-identical (LF) on every
  platform.
- Installs like a package: `npx skills@1.7.4 add
  Haybash/ai-guidance-toolkit#v2.0.0 -g`, or a git clone of the tag linked
  into each agent's skills folder. Updating means installing a newer tag, then
  running the skill in update mode in each target.
- Proves a copy's release without git. CHECKSUMS lists the SHA-256 of every
  file in the skill folder; a copy verifies only if every listed file matches
  and no unlisted file exists. The SHA-256 of CHECKSUMS identifies the
  release, and the annotated tag message records it. A git clone at the tag
  still verifies; anything else is a labeled preview.
- Adds rule-history.md: every distinct rule text released, with its revision,
  SHA-256 and releases, and the full text of each one that is not current. An
  update finds the text a target adopted by its digest, without git.
- Replaces the ledger's machine-readable part with the target lock file
  `ai-guidance.lock.json`: release, CHECKSUMS digest and, per rule, revision,
  source text digest, disposition, layer, local owners with section digests
  and the date last checked. The Markdown ledger keeps only reasons, approvals
  and exceptions. An update first reports installed against available
  revisions, and changes the lock only for rules it reconciled.
- Licenses the kit under MIT No Attribution (MIT-0), in the skill folder and
  at the repository root; SKILL.md declares `license: MIT-0`.
- Component revision 4:
  - bootstrap: Phase 1 reads the rule history and pins the release and
    CHECKSUMS digest; Phases 2, 4 and 5 propose, write and verify the lock
    file alongside the ledger.
  - versioning: release identity and verification by CHECKSUMS, earlier rule
    texts from rule-history.md, the lock file and ledger split, and the
    outdated report, which stops when the lock file names a newer release
    than the installed kit; archive-style references are removed.
  - remediation: reads the lock file and ledger; the assessment record and
    the `Guidance-Kit` trailer name the release and CHECKSUMS digest.
- Component revision 3: deployment guide (README, now `../../README.md` from
  the manifest), for the `skills` command and git installs, updates, removal
  and the lock file.
- Component revision 2: skill (SKILL.md), for the two verification methods and
  reading rule-history.md.
- All rules keep their texts and revisions.
- Compatibility: major, because the layout and the target's tracking format
  change. A 1.x Markdown-only ledger is not read as lock entries; its
  decisions are evidence for baseline recovery.
- Target action: install 2.0.0, then run the skill in update mode to create
  the lock file from the existing guidance and ledger, recording only what the
  reconciliation actually checked.

## 1.2.0 — 2026-11-10 — minor release: skill packaging, release tags and layered delivery

- Packages the kit as an agent skill. SKILL.md at the repository root is a thin
  launcher for the bootstrap: it names the kit and target folders, the files to
  read and how to check the release. `disable-model-invocation: true` and
  agents/openai.yaml keep Claude Code, VS Code, Cursor and Codex from starting
  it on their own. The README covers installing it as a personal skill, running
  and updating it, and a short paste fallback for clients without skills.
- Makes git tags the release record. Each release is the annotated tag
  `vX.Y.Z`; a source reference is kit ID, release, tag and commit, and previous
  releases are read with `git show <tag>:<path>`. The `releases/` archives are
  removed from `main`: the 1.0.0–1.1.0 tags keep them, and the entries below
  list their digests, so archive-style ledger references stay valid. The
  release history moves here from versioning.md, which keeps a pointer.
- Rule revision 2:
  - R16: delivers rules in layers. Essentials stay in each client's always-on
    instructions; file-specific rules go in file-scoped instructions where the
    client supports them; task-triggered detail is never the only place a
    critical rule appears.
- Component revision 3:
  - bootstrap: Phase 1 pins the release's tag and commit. Phase 3 adds layered
    delivery (core, file-scoped and task-triggered, with a default layer per
    rule) and Cursor and Antigravity rows; Antigravity's CLI replaced Gemini
    CLI. Phases 2, 4 and 5 plan, write and verify the layers. Phase 6 allows an
    assessment record the user approves saving.
  - remediation: an assessment record next to the ledger, saved only with
    approval, holding each run's kit release and commit, method, assessed
    target commit, rule baselines and scope, plus a finding register that
    persists across runs. Fix commits can carry `Remediation-Finding`,
    `Remediation-Batch` and `Guidance-Kit` trailers. A rerun compares itself
    with the record and reassesses only what changed.
  - versioning: tag-based source references and verification; the release
    history moves to this changelog and the detailed release steps to the
    repository's maintainer instructions; the components include the skill.
- Component revision 2: deployment guide (README), for installing and running
  the skill, re-ranked deployment options, the shorter paste fallback, links to
  bootstrap Phases 3 and 5 in place of restated copies, and a reworded
  "1.0.0 began with eighteen rules" line.
- New component at revision 1: skill (SKILL.md, with agents/openai.yaml).
- All other rules keep their revisions. The schema stays 1: archive-style
  ledger references remain valid.
- Target action: reconcile R16 and the changed components through the
  [reconciliation procedure](versioning.md#reconciliation-procedure), including
  a layer plan for each intended client. Tracked ledgers may keep archive-style
  references or move to tag and commit. Record "checked against 1.2.0" only
  after an actual reconciliation.

## 1.1.0 — 2026-11-09 — minor release: rule refinements and diagnostic logging

Tag `v1.1.0`, commit `6e9a3c151b79689f3ee1b9a1f60f28448eceb970`.
Pinned inventory SHA-256
`c6763a98cde996cb4383e1660a7c2ff4cf013a25874eee6eefe266d8eb6555a9`,
archive SHA-256
`36ef8947465d875a7cb7d41ac72cbb368fe869cfdadff4a4d468049004ae0d8e`
(`releases/1.1.0/` in that commit).

- Adds R19 (Diagnostic logging), split out of R05. R19 now owns the logging
  guidance, the severity table and Python logger defaults. R05 keeps error
  handling, logs or reports each failure once at the boundary that handles it,
  and points to R19. When reconciling, map local R05 logging clauses to R19.
- Rule revision 2:
  - R02, R03: proportionate refactoring that supports the agreed task and
    proactive reuse of existing helpers are normal scope; broader
    consolidation needs a proposal and approval.
  - R04, R06: contract docstrings move from R06 to R04, and R04 adds how to
    handle a deliberate public-contract change.
  - R05: as above, plus `raise ... from err` for preserving causes.
  - R08: confirm a dependency's identity, source and license from
    authoritative metadata before adding it or changing where it resolves from.
  - R09: deterministic, isolated tests; negative checks; unit-level or other
    suitable coverage for reusable helpers; characterization tests before
    refactoring untested behavior.
  - R10: golden files and test snapshots are assertions too.
  - R11: no check suppressions just to pass; evidence-based attribution of
    preexisting failures.
  - R13: read-only reference research versus separately approved package
    acquisition; external queries stay free of secrets.
  - R17: notice and license headers change only when policy requires it or the
    task covers them.
  - R18: remove temporary debugging code you added.
- Component revision 2:
  - bootstrap: stricter catalog rules (such as R12, R13 and R18) also govern
    the setup run; generated guidance must work without fetching external
    advice; Phase 6 treats guidance applied and validated under `MODE=apply`
    as approved for the assessment, with findings marked as resting on
    guidance not yet human-reviewed.
  - remediation: the matching `RULE_SOURCES` exception; characterization
    tests record existing behavior and whether it is approved.
  - versioning: an unreleased working copy may still declare the previous
    release but must not be presented or deployed as it; bootstrap decisions
    map explicitly to ledger outcomes.
- Unchanged at revision 1: R01, R07, R12, R14, R15, R16 and the deployment
  guide, whose edits (Quick start input names, combination notes, the rule
  summary table, count-free wording) only summarize the changes above. The
  schema stays 1.
- Target action: reconcile the changed rules and components through the
  [reconciliation procedure](versioning.md#reconciliation-procedure), including R19's
  applicability. Record "checked against 1.1.0" only after an actual
  reconciliation.

## 1.0.1 — 2026-11-08 — editorial patch: usage examples

Tag `v1.0.1`, commit `0df115882d0836c006ee29fc5353743aa5a93512`.
Pinned inventory SHA-256
`92ca538244a13f89317d31c7e170d3bf4f9751bd0ea089c0820b7da57a440dad`,
archive SHA-256
`ca0c9e46a5eb3f021de6febaa6469b6acaff44f13ace2baa0ad625da5323c501`
(`releases/1.0.1/` in that commit).

- Adds a "Mode and remediation combinations" quick reference to the deployment
  guide (README): option/default tables, all nine bootstrap `MODE` × `REMEDIATION`
  pairings, the two direct remediation invocations, example prompts and common
  paths, plus a pointer from Quick start and a current-release note.
- Editorial and meaning-preserving: it summarizes existing bootstrap and
  remediation contracts without changing them. All eighteen rule revisions, all
  four component revisions (including deployment-guide) and the schema remain 1.
- Only README.md, release.json and this history changed; bootstrap.md and
  remediation.md are byte-identical to 1.0.0. The 1.0.0 snapshot is unchanged.
- Target action: none required. Deployments reconciled against 1.0.0 have no
  rule or component changes to review; record "checked against 1.0.1" only after
  an actual reconciliation.

## 1.0.0 — 2026-11-08 — initial production release

Tag `v1.0.0`, commit `9c170c4d125a485ad6bd1cece292966fe39b1543`.
Pinned inventory SHA-256
`2de8ab64af6e03a49b5e1e065ac42bfa0ec2d6413e6a95ebfbfd9a5a0f0025dc`,
archive SHA-256
`05cc77ceebc7665669b54bd431f10a72248b1db3b4dc08078860b6078869d60c`
(`releases/1.0.0/` in that commit).

- Establishes the finalized AI Guidance Toolkit as one initial production
  baseline under source identity `ai-guidance-toolkit`, with Aneez Bashorun as author.
- Includes all eighteen development-rule groups, repository-specific adaptation,
  agent-delivery guidance, optional adherence/remediation planning and selective
  guidance updates. All rule/component revisions and the metadata schema start at 1.
- Preserves the initial source package and inventory for future comparisons.
  Subsequent changes follow the release and per-rule/component revision process;
  released baselines must not be rewritten or their revisions reset.
- The toolkit has not yet been deployed. Production is the maintainer's release
  designation, not a claim of client verification, application adherence or
  remote publication. Target adoption and remediation require separate approval.
