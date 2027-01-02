# Maintaining AI Guidance Toolkit

Instructions for coding agents working **on this repository**. This file is
repository-only, not release content, and does not apply to target
repositories that use the toolkit. The toolkit's skill folder is
`skills/ai-guidance-toolkit/`; agents running the skill do not load this file.

## Required on every task

A link never proves that a file loaded. Open it. Read adjoining files, callers and the documents that refer to the change.

Before every task, you must read `.agent-rules/core.md` in full.
Do this before planning, investigation, edits or review, even for a question or a one-line change.
Resolve all paths from the repository root. Read consecutive ranges if a view is cut short.
Identify all matching topics from the request and read them in full. Finish these reads before opening any task file. Never batch task files with instructions. Stop and report any missing or unreadable required file.

Guardrails from [the core](.agent-rules/core.md) apply immediately. Stay within approved scope. Never weaken tests to make a run pass. Keep secrets private. Verify command effects and get the required authorization before destructive actions.

## Clients and scope

Claude Code and Codex use these checkout instructions. The catalog and its
examples describe the product. They are not additional checkout instructions.
To find a directory, see the [repository index](docs/REPO_INDEX.md).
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
- **Previous decisions** — Before proposing, changing, reviewing or revisiting toolkit rules, release policy, workflows, checks, tooling or previously declined or deferred changes, you must read `.agent-rules/decisions.md`.
- **Release** — Before planning, preparing or reviewing releases or release plans, proposing or reviewing release policy, classifying changes, deciding release scope or revisions, adding binary files to the skill folder, changing hooks, licensing or packaging, or merging, tagging or pushing, you must read `.agent-rules/release.md`.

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

## Keep `main` consistent with its release

- Work on a branch, never directly on `main`. Do not commit, merge or push unless asked. Merge locally by fast-forward, never with GitHub’s merge button.
- Keep `main` identical to its declared tag for release content. Push `main` and its tag together only when asked. Keep stable IDs and anchors where possible. Never move or delete a release tag or edit a released changelog entry. Deploy only from a release tag, never a branch.
- After changing anything in `.githooks/`, run `.githooks/test-release-hooks`.
- Check the [release boundaries](.agent-rules/release.md#release-checks-and-file-boundaries) before classifying a file. Keep the repository-only list synchronized with `.githooks/release-lib.sh`.
