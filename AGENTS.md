# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is
repository-only, not release content, and does not apply to target
repositories that use the toolkit. The toolkit's skill folder is
`skills/ai-guidance-toolkit/`; agents running the skill do not load this file.

## Releases happen only when the maintainer asks

- Make the content changes you are asked for. Never bump the version or prepare
  a release as a side effect of a change, however small.
- Release preparation means any of: any change to `release.json`; adding a new
  release's entry to `CHANGELOG.md`; or creating a git tag. The files in the
  skill folder are named here without the `skills/ai-guidance-toolkit/` prefix.
- Prepare a release only when the maintainer explicitly asks for it in the
  current conversation ("bump", "release", "cut 1.1.0"). Approving a change or
  saying it looks good is not a release request. If unsure, ask.
- Until then, list the intended rule/component revision changes in your handoff
  summary, not in release files.

## One release per batch of changes

- Work on a branch, never directly on `main`. All changes to release content on
  a branch go into one release. Release content is every tracked file except
  the repository-only files listed below: the skill folder, README.md and the
  root copy of LICENSE.
- If release preparation already exists on the branch but is not yet merged into
  `main`, update it to include later changes (manifest and changelog entry)
  instead of creating another version.
- A release is final once it is merged into `main`. Never move or delete its
  tag `vX.Y.Z` or change its `CHANGELOG.md` entry; later changes go into the
  next release.
- Until its release is prepared, a branch's `release.json` still declares the
  previous release, but the branch content is not that release. Never use a
  branch as the kit source for a deployment; use a release tag.

## Preparing and merging a release

1. Compare the branch with the last release tag (`git diff vX.Y.Z`), classify
   each change as meaning, workflow or editorial, and set the affected rule and
   component revisions following
   [versioning.md](skills/ai-guidance-toolkit/versioning.md#source-identity-and-revision-conventions). Keep
   stable IDs and anchors where possible.
2. Finalize `release.json` (`release`, `released_on`, revisions) and add the
   release's entry at the top of `CHANGELOG.md`, headed
   `## X.Y.Z — <released_on> — <summary>`: changed IDs and components, the
   rationale, compatibility or retirement implications and the target action.
3. Run `.githooks/write-release-files` last, once every other skill-folder
   change is final. It writes `rule-history.md` and `CHECKSUMS` and prints the
   CHECKSUMS digest for step 6. Rerun it after any later skill-folder change.
4. Validate metadata, rules and anchors, relative links, placeholders and the
   mode/approval boundaries with existing safe facilities. Commit on the branch,
   then run `.githooks/check-release HEAD main`. It reads committed content only,
   rebuilds `CHECKSUMS` and `rule-history.md` to compare, and notes that the
   release's tag does not exist yet.
5. When asked to merge, merge locally (`git checkout main`, then
   `git merge --ff-only <branch>`) so the hooks run. Never merge with GitHub's
   merge button: no local hook runs there. If the fast-forward fails because
   `main` has moved, rebase the branch onto `main`; if `main`'s release changed,
   renumber this release and redo step 2. Then repeat from step 3.
6. Tag `main`'s new HEAD with the command step 3 printed:
   `git tag -a vX.Y.Z -m "Release X.Y.Z" -m "CHECKSUMS SHA-256: <digest>"`. Push
   `main` and the tag together (`git push origin main vX.Y.Z`) only when asked;
   the pre-push hook refuses a `main` whose release has no tag and a tag whose
   message lacks the digest.
7. Report static, client-loading and adherence evidence separately, with their
   limits. The production label and static checks do not supply the others.

## Keep `main` consistent with its release

- `main` must always match the release declared in its `release.json`: its
  release content is identical to tag `vX.Y.Z`.
- Do not commit, merge or push unless asked.
- `.githooks/pre-push` blocks pushing a `main` that breaks this, has no tag for
  its release, lowers the release or changes a released `CHANGELOG.md` entry. It
  also blocks deleting a release tag or moving one that is on the remote.
  `.githooks/post-merge` warns right after such a merge. Enable them once per
  clone with `git config core.hooksPath .githooks`.
- After changing anything in `.githooks/`, run `.githooks/test-release-hooks`.
- Repository-only files (`AGENTS.md`, `CLAUDE.md`, `.gitignore`,
  `.gitattributes`, `.githooks/`) are outside the release content and never need
  a release. The list lives in `.githooks/release-lib.sh`; keep both in step.
- The license is MIT-0: `LICENSE` in the skill folder, so installed copies
  carry it, with an identical copy at the root, where GitHub detects it, and
  `license: MIT-0` in SKILL.md's frontmatter. `check-release` enforces all
  three.
- `.gitattributes` treats every skill-folder file as text. Add a binary rule
  before adding a binary file, such as an image, to the skill folder.

## Considered and not adopted

Recorded so they are not proposed again without new information.

- **Declined:**
  - CI checks and branch protection, while all merges happen locally.
  - Lazy `%s` logging arguments as a rule; projects that want them use linters.
  - One shared reference list; the bootstrap must stay self-contained.
  - Renaming one of the `audit` values.
  - A Phase 2 pointer to the ledger mapping; tracked setup reads all of
    versioning.md.
  - Trimming the overlap between R03, R07 and R11.
  - Spelling out in R05 that retries are logged separately; R19 covers them.
  - A fixed "essential" sentence per rule, which conflicts with "adapt, do not
    paste wholesale".
  - Defaulting `check-release` to compare against `main`; that fails on older
    tags.
  - Integrating or targeting rule-sync tools (Ruler, rulesync, APM): an extra
    dependency, and a combined output drops the file-scoped layer. Also a
    custom command-line tool, and copying the kit into targets or adding it as
    a submodule.
- **Deferred:** a rule on performance and concurrency regressions (such as N+1
  queries, unbounded memory or blocking calls in async code), and a
  meaning-preserving tightening pass on the bootstrap. Also an update-reminder
  bot: if ever adopted, it only opens an issue and never edits the lock file,
  because changing the lock without a reconciliation would claim adoption that
  never happened.
- **Set aside:** hardware and system test-level rules (hardware wording in R12,
  Phase 1 test-level discovery). Browser end-to-end checks moved to To do
  (R20).

## To do

Accepted but not started. Each goes into the next release when the maintainer
asks for it.

- **2.0.0 post-release checks: after the release is pushed.** Install it on a
  clean machine with each method (`skills` command, git clone, source
  archive), then do one real run in a target.

- **Out-of-scope follow-ups in R02: minor release 2.1.0, after 2.0.0.** R02
  says what a proposal for a broader change contains, but not when to raise it,
  how to keep it from derailing the agreed task, or where an approved follow-up
  is recorded. Append to R02 (`skills/ai-guidance-toolkit/bootstrap.md:200`),
  after "If a broader change genuinely blocks completion, explain it and obtain
  a scope decision.":

  > If you find a broader change outside the agreed scope, do not start it:
  > note it briefly and finish the agreed task, raising it immediately only if
  > it blocks completion. In the handoff, propose it as a follow-up in a few
  > lines, as above. With the user's approval, record it in the repository's
  > existing backlog or issue tracker, linked to the originating task. Do not
  > create a new to-do file or remote issue unless asked.

  Keep it short: R02 is in the always-on core layer. R02 goes to revision 3;
  R18 is unchanged. The CHANGELOG target action: reconcile R02.
- **Cross-session gaps: low priority, no release planned.** Each run starts
  cold and rebuilds its state from the target's files; these cases are not yet
  covered:
  1. **Propose, then apply in a later session.** A proposal lives only in the
     conversation, so a new session must propose again. Consider an optional
     saved proposal the apply run can verify against the current target.
  2. **Interrupted apply.** The lock file is written only after checks pass, so
     a run that stops partway leaves edited guidance without lock entries. The
     next run falls back to baseline recovery; consider an explicit resume step.
  3. **Concurrent runs on one target.** Nothing prevents two sessions or
     branches from updating it at once; git conflicts in the lock file are the
     only guard.
  4. **Installed kit older than the lock file.** The outdated report assumes the
     installed release is newer. Define the response when it is older, for
     example stop and ask the user to install at least the locked release.
- **Weak or missing structure in R04: minor release 2.1.0, with the R02 item.**
  R04 covers established boundaries but not absent, inconsistent or harmful
  ones, so "do not impose by taste" can read as "accept whatever is there".
  1. Append to R04's first paragraph
     (`skills/ai-guidance-toolkit/bootstrap.md:242`), after "Do not impose a
     source-directory layout, service pattern, async design or framework by
     taste.":

     > Where boundaries are absent, inconsistent or cause problems, do not copy
     > the weakest local pattern: give new or changed code a clear
     > responsibility and boundary (R03), following the most consistent
     > reasonable existing convention. Restructure only within agreed scope;
     > note structural problems you find and propose them as follow-ups under
     > R02, with evidence of their cost.

  2. Phase 1 evidence table, Architecture row (`bootstrap.md:91`): add
     "absent, inconsistent or problematic boundaries, with evidence", so setup
     reports them and Phase 2 can offer a lightweight convention for new code
     as a **needs decision** item instead of silently adopting or ignoring the
     status quo.

  R04 goes to revision 3 (meaning change); bootstrap's component revision is
  raised once for the release anyway. R04 stays file-scoped (Python source).
  CHANGELOG target action: reconcile R04.
- **Browser end-to-end verification: minor release 2.1.0, with the R02 and R04
  items.** Nothing covers checking a browser UI, the cost of starting an
  environment for it, or cleaning up what a check started. The kit stays
  Python-scoped: Python projects that serve a browser UI (such as Django, Flask
  or FastAPI with templates, or Streamlit).
  1. Add R20 to `skills/ai-guidance-toolkit/bootstrap.md`, after R19:

     > ### R20 — Proportionate browser end-to-end verification
     >
     > Applies only where the project serves a browser UI and a local
     > environment starts cheaply with what the repository already defines,
     > such as a dev-server command, Compose file or dev container. When a
     > change affects user-visible behavior, verify the affected flow in a
     > headless browser with the project's existing UI testing tool. If it has
     > none, propose one under R02 and R08; do not add a browser tool, container
     > setup or CI job without approval.
     >
     > Keep it proportionate. Check only the flows the change affects, and
     > reuse one running environment for all checks in a task. Prefer
     > assertions on page state to reading screenshots. Capture screenshots of
     > key states as evidence; record video only for a failure or when asked.
     > Keep captures in a temporary or ignored directory, never committed.
     > Report their paths rather than loading them into the conversation,
     > unless a visual check needs it. If starting the environment would be
     > slow, costly, or need external services or secrets, do not start it:
     > report the check as not run (R11).
     >
     > Where the project keeps end-to-end tests, add or update a few for the
     > critical user journeys the change affects, in addition to unit and
     > integration tests, not instead of them. Follow R09: wait on conditions,
     > not sleeps, and use seeded data without real external services. Keep
     > them separate from the fast default suite where the project does. Do not
     > add them to deployment pipelines without approval.
     >
     > Prefer structural snapshots (page structure or visible text) to pixel
     > screenshots compared against a stored baseline. Add pixel baselines only
     > where the project already uses them, or with approval under R02. Keep
     > them few and create them in a pinned environment such as the project's
     > container, with changing areas masked. Updating any stored snapshot
     > follows R10.

  2. Snapshots and golden files, for all tests, not only browser ones:
     - Append to R10's second paragraph
       (`skills/ai-guidance-toolkit/bootstrap.md:369`), after "never
       regenerate or bulk-update them merely to make a run pass.":

       > When a feature changes on purpose, update only the entries it should
       > change, in the same change, and treat other failures as regressions.
       > A new baseline is the reference only after someone reviews it. Delete
       > the baselines of removed behavior on purpose. Never run a
       > snapshot-update-all command without checking each resulting diff.

     - Append to R09's first paragraph, after "introducing infrastructure
       requires approval under R02.":

       > If the project has no snapshot or golden-file convention, do not add
       > snapshot tests on your own: propose one covering what to snapshot and
       > of which kind, the tool, the baseline location, what to normalize or
       > mask, the review rule for updates, and failing in CI when a baseline
       > is missing rather than creating it. Once approved, record it in the
       > project's test guidance.

     - Phase 1 evidence table, Validation row: add "snapshot or golden-file
       convention, if any". Phase 2: a missing convention that the project's
       tests would need is a **needs decision** item.

  3. Append to R12 (core layer, so cleanup covers every environment, not only
     browser checks):

     > Stop the processes you started and remove the containers, volumes,
     > networks, browser profiles and temporary files you created for
     > validation, then confirm none remain. Remove only what you created.

  4. Bootstrap:
     - Phase 1 evidence table, Validation row: add "browser UI testing tool
       and how a local environment starts, with its startup cost".
     - Phase 2: R20 is "not applicable" when the project has no browser UI.
     - Layered delivery table: R20 is task-triggered ("Use when a change
       affects the user-visible behavior of a browser UI"), and file-scoped
       for end-to-end test files.
  5. At release: in release.json, add R20 at revision 1, with owner
     `bootstrap.md#r20--proportionate-browser-end-to-end-verification`, and
     raise R09 and R10 to revision 3 and R12 to revision 2. Add an R20 row to
     README.md's rule table and mention snapshot updates in its R09–R11 row.
     The CHANGELOG target action: adopt R20 or record it as not applicable;
     reconcile R09, R10 and R12. The release script regenerates
     rule-history.md.
