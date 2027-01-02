---
name: ai-guidance-toolkit
description: Sets up, updates or audits a Python repository's development and AI coding-agent guidance using verbatim toolkit rules and explicit local decisions, with an optional read-only adherence assessment. Use only when the user explicitly asks to run AI Guidance Toolkit, or to set up, update or audit a repository's guidance with it. Not for ordinary coding tasks.
argument-hint: "[MODE=audit|propose|apply] [REMEDIATION=off|audit|plan] [TARGET_ROOT=path]"
disable-model-invocation: true
license: MIT-0
compatibility: Needs read access to the target repository. Verifying the kit's release needs a SHA-256 tool (shasum, sha256sum, PowerShell or Python) or git.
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
- **Maintainer files:** when this folder sits in a clone of the kit's repository,
  the files outside it (AGENTS.md, CLAUDE.md, .githooks/) are for the kit's
  maintainers. Ignore them during a run.
- **People's guide:** [deployment-guide.md](deployment-guide.md) is for the
  person who installs and runs the kit. A run does not need it.
- **Static review:** Phase 5 includes the shared layout checks. The optional
  [Python example](scripts/layout.py) checks a supplied inventory in memory.
  No run requires executing it or copying it into the target.

## Inputs

Take input values from the user's request, for example
`MODE=apply REMEDIATION=plan`. The bootstrap's
[optional inputs](bootstrap.md#optional-inputs) define every input and its
default; the defaults are `MODE=propose` and `REMEDIATION=off`.

Decide first whether the target needs a
[first setup or an update](bootstrap.md#first-setup-or-update). Stop if its
records fit neither. An assessment on its own (item 3 below) skips this choice.
Audit and propose write nothing. Compare existing wording with the source even
if a recorded digest matches. For propose or apply, present a
[single proposal](bootstrap.md#one-proposal-and-approval).
Apply only authorized changes. Keep selected rules intact, additions separate
and only the approved replacement in its scope. Pass the offline checks before
advancing records, and the [live checks](bootstrap.md#live-checks-and-records)
before a move. Saving an assessment and executing a remediation batch each
require separate approval.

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
   the bootstrap. For tracked assessments, follow its [delivery checks](remediation.md#stage-a--establish-an-auditable-baseline)
   even when running independently. Report missing evidence as unverified.
4. [rule-history.md](rule-history.md): its index for tracked setup, which gives
   each rule text's digest for the lock file, and all of it during an update,
   where its entries are the earlier rule texts the reconciliation compares
   against. Its rules are not current.

## Release

Before proposing changes, verify the kit release and report it with the kit
folder you used. Either method below verifies it. If neither succeeds or you
cannot run them, the kit is unreleased or unverified: label the run a preview and
do not record tracked adoption.

**Checksums, with or without git.** In the kit folder:

1. Hash every file except CHECKSUMS with SHA-256, skipping operating-system
   metadata (`.DS_Store`, `Thumbs.db`, `desktop.ini`).
2. Every file listed in [CHECKSUMS](CHECKSUMS) must exist with its listed
   SHA-256, and no unlisted file may exist. A missing, changed or unlisted file
   fails.
3. The release is the one [release.json](release.json) declares.

Use any available tool: `shasum -a 256 -c CHECKSUMS` or `sha256sum -c CHECKSUMS`,
PowerShell `Get-FileHash -Algorithm SHA256` (compare hex case-insensitively) or
Python's `hashlib`. Checking the listed files is not enough: also list every
file in the folder, including subfolders, to find unlisted ones. The kit folder
may be a symlink: follow it, for example with `find -L <folder> -type f`. A
listing that fails or returns nothing means the check did not run, so the kit
is unverified.

**Git clone.** When the kit folder is in a clone of the kit's repository, run
these read-only commands there:

- `git describe --tags --exact-match HEAD`: must print `v` followed by the
  release in release.json.
- `git rev-parse HEAD`: the release commit.
- `git status --porcelain`: must print nothing.

Report the kit ID, the release, the SHA-256 of the CHECKSUMS file itself and,
with the git method, the tag and commit. That digest identifies the release's
exact files, and the release's annotated tag message records it. Read earlier
rule texts from rule-history.md. Do not fetch, install, check out or switch
releases; installing a release is the user's choice.
