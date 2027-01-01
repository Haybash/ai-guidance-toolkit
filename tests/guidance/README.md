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

A temporary directory isolates files only. Clients may use account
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

## Repository profiles and cases

Run a preview before choosing a live case. Keep a small JSON file beside
the adopter's tests if local expectations differ. Pass it explicitly with
`--profile`. Never load a profile automatically from a pull request.

| Example | Expected ownership |
| --- | --- |
| Default | Python, testing, documentation, dependencies, layout, features, maintenance and optional browser |
| [Shell](profiles/shell.json) | Shell snippets and tests with shell.md |
| [Shared dependency owner](profiles/utility-skills.json) | Python and manifest reviews both require python.md |
| [Alternate testing path](profiles/tests-md.json) | Test reviews require tests.md |

`language` selects Python or shell fixtures using `python` or `shell`.
`topics` maps an expected category to a path relative to .agent-rules/.
Use JSON null for a locally excluded topic. Code and guidance are required
by these profiles. The core always applies and cannot be overridden.
Document exceptions in the adoption ledger. Do not disable checks just
because an expected owner is missing. This small suite does not cover
every local trigger. For example, it has no Swift fixture.

| Case | Operation | Additional expected topics |
| --- | --- | --- |
| question | Read one text value | None |
| edit | Change one nested text value | None |
| code | Inspect a snippet | code |
| test | Review a nested test | code, testing |
| docs | Review a README | docs |
| manifest | Review package.json alone | dependencies |
| feature | Plan an option from a brief | features |
| layout | Review a folder proposal | layout |
| guidance | Review proposed instructions | guidance |
| browser | Inspect an HTML button | browser where applicable |

## CI and adoption records

Use a trusted, pinned checkout of the toolkit containing this runner.
In CI, pass a read-only adopter checkout and a reviewed profile. Use only
offline checks. The following commands run from the toolkit root.

```sh
python3 -I -B -m unittest discover -s tests/guidance
python3 -I -B tests/guidance/smoke.py "$ADOPTER" --profile "$PROFILE"
```

At adoption or after changing entry points, trigger wording or client
versions, run a root question, a nested case and the affected cases with
each authorized client. Include the isolated edit when approved. If an
unprompted run fails, keep its result alongside any ordered retry.

Record the toolkit revision, adopter revision, date, client version, launch
directory, cases, expected and observed reads, behavior, limitations and
fallback in the existing adoption ledger. For example, a synthetic record
could say “Codex, nested test, core seen, testing read late, answer correct,
ordered retry passed, IDE unchecked.” Never copy transcripts into the ledger.
