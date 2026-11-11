# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is
repository-only, not release content, and does not apply to target
repositories that use the toolkit. The repository root is also the toolkit's
skill folder; agents running the skill do not load this file.

## Releases happen only when the maintainer asks

- Make the content changes you are asked for. Never bump the version or prepare
  a release as a side effect of a change, however small.
- Release preparation means any of: any change to `release.json`; adding a new
  release's entry to `CHANGELOG.md`; adding, changing or removing anything under
  `releases/`; or creating a git tag.
- Prepare a release only when the maintainer explicitly asks for it in the
  current conversation ("bump", "release", "cut 1.1.0"). Approving a change or
  saying it looks good is not a release request. If unsure, ask.
- Until then, list the intended rule/component revision changes in your handoff
  summary, not in release files.

## One release per batch of changes

- Work on a branch, never directly on `main`. All changes to release content on
  a branch go into one release. Release content is every tracked file except
  the repository-only files listed below.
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
   [versioning.md](versioning.md#source-identity-and-revision-conventions). Keep
   stable IDs and anchors where possible.
2. Finalize `release.json` (`release`, `released_on`, revisions) and add the
   release's entry at the top of `CHANGELOG.md`, headed
   `## X.Y.Z — <released_on> — <summary>`: changed IDs and components, the
   rationale, compatibility or retirement implications and the target action.
3. Validate metadata, rules and anchors, relative links, placeholders and the
   mode/approval boundaries with existing safe facilities. Commit on the branch,
   then run `.githooks/check-release HEAD main`. It reads committed content only
   and notes that the release's tag does not exist yet.
4. When asked to merge, merge locally (`git checkout main`, then
   `git merge --ff-only <branch>`) so the hooks run. Never merge with GitHub's
   merge button: no local hook runs there. If the fast-forward fails because
   `main` has moved, rebase the branch onto `main`; if `main`'s release changed,
   renumber this release and redo step 2. Then repeat from step 3.
5. Tag `main`'s new HEAD with `git tag -a vX.Y.Z -m "Release X.Y.Z"`. Push `main`
   and the tag together (`git push origin main vX.Y.Z`) only when asked; the
   pre-push hook refuses a `main` whose release has no tag.
6. Report static, client-loading and adherence evidence separately, with their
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
- Repository-only files (`AGENTS.md`, `CLAUDE.md`, `.gitignore`, `.githooks/`)
  are outside the release content and never need a release. The list lives in
  `.githooks/release-lib.sh`; keep both in step.

## Considered and not adopted

Recorded so they are not proposed again without new information.

- **Declined:**
  - CI checks and branch protection, while all merges happen locally.
  - Lazy `%s` logging arguments as a rule; projects that want them use linters.
  - One shared reference list; the bootstrap must stay self-contained.
  - Renaming one of the `audit` values.
  - A LICENSE file; no license has been chosen and the repository is private.
  - A Phase 2 pointer to the ledger mapping; tracked setup reads all of
    versioning.md.
  - Trimming the overlap between R03, R07 and R11.
  - Spelling out in R05 that retries are logged separately; R19 covers them.
  - A fixed "essential" sentence per rule, which conflicts with "adapt, do not
    paste wholesale".
  - Defaulting `check-release` to compare against `main`; that fails on older
    tags.
- **Deferred:** a rule on performance and concurrency regressions (such as N+1
  queries, unbounded memory or blocking calls in async code), and a
  meaning-preserving tightening pass on the bootstrap.
- **Set aside:** hardware, system and integration test-level rules (a new R20,
  hardware wording in R12, Phase 1 test-level discovery).

## To do

Accepted but not started. Each goes into the next release when the maintainer
asks for it.

- **Release the skill-based deployment**, only when the maintainer asks. Its
  content is on branch `skill-deployment`: the skill packaging, release tags as
  the release record with CHANGELOG.md and tag-based hooks, layered rule
  delivery (Cursor and Antigravity rows; Antigravity's CLI replaced Gemini CLI),
  the remediation assessment record, and the README tidy, which includes the
  reworded "1.0.0 began with eighteen rules" line. It is one minor release,
  1.2.0:
  - Push `v1.1.0` first; GitHub does not have it yet.
  - Remove `releases/`; the 1.0.0–1.1.0 tags keep it.
  - release.json: rule R16 to revision 2; components bootstrap, remediation and
    versioning to 3 and deployment-guide to 2; add a `skill` component
    (SKILL.md and agents/openai.yaml) at revision 1; schema stays 1, since
    archive-style ledger references stay valid.
  - CHANGELOG.md entry with the target action: reconcile R16 and the changed
    components; tracked ledgers may keep archive-style references.
  - Then the usual check, fast-forward merge, tag, and push of `main` with the
    tag.
