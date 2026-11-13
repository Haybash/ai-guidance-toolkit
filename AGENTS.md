# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is
repository-only, not release content, and does not apply to target
repositories that use the toolkit. The repository root is also the toolkit's
skill folder; agents running the skill do not load this file.

## Releases happen only when the maintainer asks

- Make the content changes you are asked for. Never bump the version or prepare
  a release as a side effect of a change, however small.
- Release preparation means any of: any change to `release.json`; adding a new
  release's entry to `CHANGELOG.md`; or creating a git tag.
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
  - A LICENSE file: declined while the repository was private; reopened for
    2.0.0 (To do, step 9).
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
- **Set aside:** hardware, system and integration test-level rules (a new R20,
  hardware wording in R12, Phase 1 test-level discovery).

## To do

Accepted but not started. Each goes into the next release when the maintainer
asks for it.

- **Package-style distribution: major release 2.0.0, only when the maintainer
  asks.** Anyone installs the kit with one command, with or without git; a copy
  proves which release it is; updating a target works like updating a package.
  The five functions stay as they are, including the three delivery layers. The
  repository will become public. Nobody has deployed the kit, so no
  compatibility with existing deployments or ledgers is needed. Do steps 1–8 in
  this order:
  1. **Layout.** Move the skill into `skills/ai-guidance-toolkit/`: SKILL.md,
     agents/openai.yaml, bootstrap.md, remediation.md, versioning.md,
     release.json, CHANGELOG.md, CHECKSUMS and rule-history.md. The root keeps
     README.md, AGENTS.md, CLAUDE.md, `.githooks/`, `.gitignore`, a new
     `.gitattributes` and, once chosen, LICENSE. Release content is the skill
     folder plus README.md. Update links, hook paths and the repository-only
     list in `release-lib.sh`. The hooks still accept the root layout of tags
     up to v1.2.0.
  2. **`.gitattributes`.** Skill-folder files stay byte-identical on every
     platform (LF, no conversion), so checksums match on Windows.
  3. **CHECKSUMS.** SHA-256 of every skill-folder file except CHECKSUMS, written
     by a new release script in `.githooks/`. A copy verifies only if every
     listed file matches and no unlisted file exists, ignoring operating-system
     noise such as `.DS_Store` and `Thumbs.db`. A run reports the SHA-256 of
     CHECKSUMS; the annotated tag message records it. CHANGELOG.md cannot,
     because CHECKSUMS lists it.
  4. **SKILL.md release check.** Verified means a clean clone at the release tag
     (as now) or a CHECKSUMS match plus release.json, using any available
     hasher: shasum, sha256sum, PowerShell `Get-FileHash` or Python. Anything
     else is a labeled preview.
  5. **rule-history.md.** Full text of every earlier revision of each rule,
     keyed by rule ID, revision and the release that introduced it, generated
     from the tags by the release script. R05 revision 1 stays whole, from
     before R19 was split out. Header: "Earlier rule revisions for updates. Not
     current rules." SKILL.md reads it only during an update; it lets
     three-way reconciliation work without git.
  6. **Target lock file** (name to be decided), replacing the ledger's
     machine-readable part. Fields: schema_version, kit_id, release, CHECKSUMS
     digest; per rule: revision, disposition, layer, local owners, a digest of
     the reviewed local text (versioning.md's section-digest rule) and the date
     last checked. The Markdown ledger keeps only reasons, approvals and
     exceptions; no field lives in both, and both stay out of always-on
     context. An update run reports installed versus available revisions, like
     `npm outdated`, and changes the lock only for rules it reconciled. Remove
     the Markdown-only ledger format and archive-style references; released
     CHANGELOG entries stay as they are.
  7. **Install docs (README.md).** Main:
     `npx skills@<pinned version> add Haybash/ai-guidance-toolkit#vX.Y.Z -g`.
     Equal alternative: a git clone of the tag, linked as now. Update: install
     the new tag, then run the skill in update mode in each target. Check the
     `skills` command's flags, ref pinning and copy-versus-link behavior against
     its documentation. Remove the "cloning needs access" note. A Claude Code
     plugin marketplace file is optional and can wait.
  8. **Hooks and tests.** check-release validates the layout, CHECKSUMS in both
     directions (changed and unlisted files), a rebuilt rule-history.md
     matching the shipped one, and the SKILL.md and openai.yaml settings at
     their new paths. Add a test for each, and one showing the root-layout tags
     up to v1.2.0 still pass.
  9. **Public readiness.** The maintainer chooses a license; the earlier decline
     assumed a private repository. Check release content for private paths and
     other personal details before the repository goes public.
  10. **Revisions.** Release 2.0.0, major because the layout and ledger format
      change. Raise bootstrap, versioning, skill and deployment-guide; raise
      remediation only if its assessment record changes to refer to the lock
      file. Rule revisions and delivery layers stay as they are.
