---
name: ai-guidance-toolkit
description: Sets up, updates or audits the development and AI coding-agent guidance of a Python repository by adapting AI Guidance Toolkit's rules to that repository's own conventions, with an optional read-only adherence assessment. Use only when the user explicitly asks to run AI Guidance Toolkit, or to set up, update or audit a repository's guidance with it. Not for ordinary coding tasks.
argument-hint: "[MODE=audit|propose|apply] [REMEDIATION=off|audit|plan] [TARGET_ROOT=path]"
disable-model-invocation: true
compatibility: Needs read access to the target repository. Tracked setup and updates also need git to read this kit's release tags.
---

# AI Guidance Toolkit

This skill starts the AI Guidance Toolkit workflow. [bootstrap.md](bootstrap.md)
owns the workflow, its inputs and its rule catalog; this file only says where
things are and what to read. A run is a guidance setup, update or audit task. It
does not authorize application changes, installs, commits or publishing.

## Kit and target

- **Kit source:** the folder that contains this file. Resolve every relative link
  in the kit's files against this folder, never against the target repository.
  Do not edit anything in this folder.
- **Target:** `TARGET_ROOT` if the user gave one, otherwise the current workspace
  when it is unambiguous. If the workspace is this kit's own repository, or the
  target is unclear, ask before continuing.
- **Maintainer files:** AGENTS.md, CLAUDE.md and .githooks/ in this folder are
  for the kit's maintainers. Ignore them during a run.

## Inputs

Take input values from the user's request, for example
`MODE=apply REMEDIATION=plan`. The bootstrap's
[optional inputs](bootstrap.md#optional-inputs) define every input and its
default; the defaults are `MODE=propose` and `REMEDIATION=off`.

## What to read

Read each file in full when its step applies. A link or a summary is not a read.

1. [bootstrap.md](bootstrap.md), always, unless item 3's exception applies.
   Follow it as the task instructions; its operating boundaries apply for the
   whole run.
2. [release.json](release.json) and [versioning.md](versioning.md), for tracked
   setup or an update, when the bootstrap's Phase 1 calls for them.
3. [remediation.md](remediation.md), only when `REMEDIATION` is `audit` or `plan`
   (bootstrap Phase 6). If the user asks only for the adherence assessment of a
   repository that already has approved rules, follow remediation.md instead of
   the bootstrap.

## Release

Before proposing changes, identify the kit release and report it with the kit
folder you used. Run these read-only commands in the kit folder:

- `git describe --tags --exact-match HEAD`: the release tag. It must be `v`
  followed by the release declared in [release.json](release.json).
- `git rev-parse HEAD`: the commit, recorded with the tag as the source reference.
- `git status --porcelain`: must print nothing.

If a check fails, the folder is not a git clone, or you cannot run the commands,
the kit is unreleased or unverified: label the run a preview and do not record
tracked adoption. Read a previous release that the target's ledger refers to
with `git show <tag>:<path>` in the kit folder. Do not fetch, check out or
switch releases in the kit folder; that is the user's choice.
