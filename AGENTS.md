# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is
repository-only, not release content, and does not apply to target
repositories that use the toolkit. The toolkit's skill folder is
`skills/ai-guidance-toolkit/`; agents running the skill do not load this file.

## Required on every task

Before every task, you must read `.agent-rules/core.md` in full.
Do this before planning, investigation, edits or review, even for a question or a one-line change.
Resolve all paths from the repository root. Read consecutive ranges if a view is cut short.
Open every matching topic below too. Stop and report any missing or unreadable required file.

Guardrails from [the core](.agent-rules/core.md) apply immediately. Stay within approved scope. Never weaken tests to make a run pass. Keep secrets private. Verify command effects and get the required authorization before destructive actions.

## Clients and scope

Claude Code and Codex use these checkout instructions. The catalog and its
examples describe the product. They are not additional checkout instructions.
Use native discovery of the root `AGENTS.md`. At startup in a subfolder,
check that the root file is present in context. Open it explicitly if unsure.

Tested modes are headless Claude Code (`claude -p`) and Codex CLI
(`codex exec`). Verify other modes before relying on discovery.

## File-specific guidance

Before work, open every matching file in full, even for a one-line change.
Resolve paths from the repository root. Stop and report a missing required file.

- **Code and contracts** — You must read `.agent-rules/python.md` before designing, editing or reviewing Python, scripts, CLI entry points, public contracts or data formats.
- **Dependencies** — You must read `.agent-rules/dependencies.md` before choosing or acquiring tools or dependencies, deciding runtime support or changing or reviewing packaging, manifests, installation or CI.
- **Testing** — You must read `.agent-rules/testing.md` before planning tests, changing or reviewing behavior, refactoring, or editing or reviewing tests, fixtures or expected outputs.
- **Documentation** — You must read `.agent-rules/documentation.md` before writing or reviewing documentation, including READMEs, user guides, reference documents and skill Markdown.
- **Guidance maintenance** — You must read `.agent-rules/ai-guidance/maintenance.md` before writing or reviewing agent instructions, skills, project memory, client files or anything under `.agent-rules/`.
- **Repository layout** — You must read `.agent-rules/layout.md` before proposing or reviewing a layout, placing files or changing directories.
- **Features** — You must read `.agent-rules/features.md` before planning, designing, implementing, retiring or reviewing features, options or parallel workflows, before choosing files.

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
   stable IDs and anchors where possible. Re-check the per-client notes in the
   bootstrap's Phase 3 and the deployment guide's install section and references
   against their official sources, and update their checked-on dates; a
   correction is a skill-folder change like any other.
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
  `.gitattributes`, `.githooks/`, root `tests/` and root `.agent-rules/`,
  including its adoption lock and ledger) are outside the release content
  and never need a release. Keep this list in step with
  `.githooks/release-lib.sh`. The skill folder stays protected in full.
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
  - Rewriting selected rules or reducing them to an essential sentence. A
    matching section digest can preserve omissions, as the [historical
    cases](tests/README.md) show. Compare each complete rule with its source.
  - Per-point checklists, quote tables, mandatory bullet tags and individual
    sign-offs. They repeat the source review at every adoption. Keep one
    proposal with the evidence needed to decide actual differences.
  - Hedge-word scores and extra model judges. Neither can establish local
    authority or applicability. Extra calls also add cost and dependencies.
  - Automatic restoration or blanket replacement. Either can erase stronger
    policy or an approved exception. Keep decisions explicit and preserve
    the ledger. Per-rule lock fields would require migration when existing
    source references and owner digests already support direct comparisons.
  - Putting every rule in the root loads irrelevant detail on ordinary tasks.
    Keep scoped owners and verify read paths alongside the text.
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
  Phase 1 test-level discovery). Browser end-to-end checks shipped as R20
  in 2.2.0.

## To do

Accepted but not started. Each goes into the next release when the maintainer
asks for it. Each item quotes the sentence its change follows; find it by that
text, not by line number.

None at present.
