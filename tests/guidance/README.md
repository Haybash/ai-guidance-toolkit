# Check which guidance agents read

Run from a trusted toolkit checkout with Python 3.9 or newer. The installed
skill does not include these tests. Start with the offline preview.

```sh
python3 -I -B tests/guidance/smoke.py /path/to/adopter
python3 -I -B tests/guidance/smoke.py /path/to/utility-skills \
  --profile tests/guidance/profiles/utility-skills.json --case manifest
```

## Offline checks

The default command uses the toolkit's [layout checker](../../skills/ai-guidance-toolkit/scripts/layout.py)
on native v2.17 guidance. It checks the unconditional core read, named
topic paths and any tracked owner digests. It also lists expected routes.
It cannot tell whether a sentence covers every trigger or whether a client
followed it. Review wording such as whether a dependency rule also applies
to a manifest-only review. No model, network, or adopter code runs.

Use a trusted checkout without concurrent edits. The inventory skips Git,
node_modules, Python caches, .venv and Claude worktrees. It rejects linked
guidance files, personal Claude overrides and files over 2 MB. It handles
Markdown lock owners, the 22 v2.17 rule decisions and native discovery.
Import-based layouts need a separate check.

## Live checks cost model calls

Use an approved client and service with reviewed, shareable guidance only.
Run from an ordinary terminal outside any agent session. Never point live
mode at a private repository or an untrusted branch. Run one case per command.

```sh
python3 -I -B tests/guidance/smoke.py /path/to/utility-skills \
  --profile tests/guidance/profiles/utility-skills.json \
  --live claude --case test --allow-model-call
```

Choose `claude`, `codex` or `copilot`. Live mode needs POSIX, Git and an
authenticated CLI. The client sees a temporary Git repository containing
the root AGENTS.md, .agent-rules Markdown except the ledger, synthetic
markers and a task file. No application, lock, ledger or nested AGENTS.md
is copied. Nested instruction layouts are rejected. Missing supporting
documents can affect a run. Only `edit` requests a write to the fixture.
The runner compares fixture bytes, removes the temporary directory and
does not store raw transcripts.

A temporary directory is **not a sandbox**. Clients may use account
permissions, global instructions, hooks, tools, logging or external services
from their environment. Review these first. Claude limits setting sources
to project and local, skips external MCP configuration and disables slash
commands. Codex uses the configured client with an empty project fallback
list and read-only mode except for the edit. Copilot disables built-in MCP
servers and uses an explicit reading sequence. For Claude or Codex, rerun
with `--ordered` to test the same fallback. Record both outcomes. The
fallback mentions documentation, so it cannot establish independent README
routing. Never enable paid probes automatically in CI.

## How to read a result

- Exit 0 means the selected check passed. Offline success says nothing
  about live clients.
- Exit 1 means invalid guidance or an unverified live result. Look at
  `incomplete_or_late`, the answer, core receipt and file checks separately.
- Exit 2 covers usage errors, unavailable clients, skipped topics, timeouts
  and inconclusive execution. Check the CLI version and sign-in locally.
  Do not publish raw client streams.
- Extra reads are reported separately. They may be useful local requirements.

The runner searches successful tool output for both markers and every
nonblank guidance line before the first observed task operation. A target
named in a command or revealed alongside rules counts as early access.
The random task value checks the answer. A second random code tests one
core instruction. Output can repeat lines or be truncated before a model
sees it. Codex aggregated command output in particular can differ from model
context. These are observations of particular tool streams and behavior,
not proof of universal compliance, startup inclusion or IDE behavior.
