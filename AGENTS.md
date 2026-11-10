# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is not
part of the toolkit's released sources (it is in no release archive) and does
not apply to target repositories that use the toolkit.

## Releases happen only when the maintainer asks

- Make the content changes you are asked for. Never bump the version or prepare
  a release as a side effect of a change, however small.
- Release preparation means any of: any change to `release.json`; adding a
  release-history entry to `versioning.md`; adding or changing anything under
  `releases/`; or creating a git tag.
- Prepare a release only when the maintainer explicitly asks for it in the
  current conversation ("bump", "release", "cut 1.1.0"). Approving a change or
  saying it looks good is not a release request. If unsure, ask.
- Until then, list the intended rule/component revision changes in your handoff
  summary, not in release files.

## One release per batch of changes

- Work on a branch, never directly on `main`. All changes to the five source
  files on a branch go into one release.
- If release preparation already exists on the branch but is not yet merged into
  `main`, update it to include later changes (manifest, history entry, archive,
  inventory and index pins) instead of creating another version.
- A release is final once it is merged into `main`. Never modify a merged
  release's snapshot (`releases/<version>/`) or its index entry; later changes
  go into the next release.
- Until its release is prepared, a branch's `release.json` still declares the
  previous release, but the branch content is not that release. Never use a
  branch as the kit source for a deployment; use `main` or a preserved archive.

## Preparing and merging a release

Follow [versioning.md](versioning.md#maintaining-the-next-release). In this
repository, the archive step and the merge work like this:

1. Finalize `release.json` (`release`, `released_on`, revisions) and the
   release-history entry in `versioning.md`. Both files go into the archive.
2. Run `.githooks/build-release X.Y.Z`. It builds `releases/X.Y.Z/` without
   filesystem metadata and prints both digests and the tools used. Record all
   of them under a `## X.Y.Z — ...` entry in `releases/README.md`.
3. After committing on the branch, run `.githooks/check-release HEAD main`; it
   reads committed content only.
4. When asked to merge, merge locally (`git checkout main`, then
   `git merge --ff-only <branch>`) so the hooks run. Never merge with GitHub's
   merge button: no local hook runs there. If the fast-forward fails because
   `main` has moved, rebase the branch onto `main`. If `main`'s release changed,
   renumber this release and redo steps 1–2; if only the five source files
   changed, redo step 2. Then repeat from step 3.
5. Tag `main`'s new HEAD with `git tag -a vX.Y.Z -m "Release X.Y.Z"`. Push
   `main` and the tag only when asked.

## Keep `main` consistent with its release

- `main` must always match the release declared in its `release.json`: the five
  source files match `releases/<release>/SHA256SUMS`, the archive and the index
  pins.
- Do not commit, merge or push unless asked.
- `.githooks/pre-push` blocks pushing a `main` that breaks this, lowers the
  release, or changes an already-released snapshot or index entry.
  `.githooks/post-merge` warns right after such a merge. Enable them once per
  clone with `git config core.hooksPath .githooks`; they need `python3`.
- After changing anything in `.githooks/`, run `.githooks/test-release-hooks`.
- Repository-only files (`AGENTS.md`, `CLAUDE.md`, `.gitignore`, `.githooks/`)
  are outside the release set and never need a release.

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
