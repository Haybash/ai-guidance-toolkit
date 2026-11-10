# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is not
part of the toolkit's released sources (it is in no release archive) and does
not apply to target repositories that use the toolkit.

## Releases happen only when the maintainer asks

- Make the content changes you are asked for. Never bump the version or prepare
  a release as a side effect of a change, however small.
- Release preparation means any of: changing `release`, `released_on` or any
  revision in `release.json`; adding a release-history entry to `versioning.md`;
  adding or changing anything under `releases/`; or creating a git tag.
- Prepare a release only when the maintainer explicitly asks for it in the
  current conversation ("bump", "release", "cut 1.1.0"). Approving a change or
  saying it looks good is not a release request. If unsure, ask.
- Until then, list the intended rule/component revision changes in your handoff
  summary, not in release files.

## One release per batch of changes

- Work on a branch, never directly on `main`. All changes on a branch go into
  one release.
- If release preparation already exists on the branch but is not yet merged into
  `main`, update it to include later changes (manifest, history entry, archive,
  inventory and index pins) instead of creating another version.
- A release is final once it is merged into `main`. Never modify a merged
  release's snapshot (`releases/<version>/`) or its index entry; later changes
  go into the next release.

## Keep `main` consistent with its release

- `main` must always match the release declared in its `release.json`: the five
  source files match `releases/<release>/SHA256SUMS`, the archive and the index
  pins. Prepare the release on the branch as its last step, then merge.
- Do not commit, merge or push unless asked.
- `.githooks/pre-push` blocks pushing a `main` that breaks this, and
  `.githooks/post-merge` warns right after such a merge. Enable them once per
  clone with `git config core.hooksPath .githooks`.
- Repository-only files (`AGENTS.md`, `CLAUDE.md`, `.gitignore`, `.githooks/`)
  are outside the release set and never need a release.

The release procedure itself is in
[versioning.md](versioning.md#maintaining-the-next-release).
