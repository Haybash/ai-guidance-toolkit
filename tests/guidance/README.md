# Check which guidance agents read

Run from a trusted toolkit checkout with Python 3.9 or newer. The installed
skill does not include these tests. Start with the offline preview.

```sh
python3 -I -B tests/guidance/smoke.py . --profile tests/guidance/profiles/toolkit.json --case test
```

## Follow one test review

1. **Input.** The command above selects the toolkit's own checkout (`.`)
   and a prompt about a small Python test. The [profile](profiles/toolkit.json)
   lists what must be in the instructions. The [case](scenarios.py) says
   which rules the task needs.
2. **Offline result.** The [runner](smoke.py) checks the whole layout first.
   The preview for `sub/test_sample.py` lists `core.md`, `python.md` and
   `testing.md`. The core applies to every task. A Python test needs both
   code and testing rules. No client has opened anything yet.
3. **Optional live result.** With permission, [a client](clients.py) starts
   in the temporary `sub/` folder. It gets a request to report the literal
   compared in a test. The runner looks for complete guidance in successful
   tool results before the test is opened. The answer must include both
   the random value from the test and a separate code from the core.
4. **Interpretation.** An agent can answer correctly and still fail.
   If it reads the test before `testing.md`, the result lists that path
   under `incomplete_or_late`. Check the trace limitations below before
   deciding whether to change a rule or retry with explicit instructions.

The toolkit profile checks the opening instructions under **File-specific
guidance** and the trigger wording on all seven shared reads, plus the
release and decision reads. For example, removing “manifests” from the
dependency line fails even when its link works. The [regression tests](test_sections.py)
exercise these changes without a lock. Each prompt samples one situation.
The manifest prompt alone cannot establish how an agent handles a CI review.

## When to run and what it costs

| Check | When to run | What it uses |
| --- | --- | --- |
| Runner unit tests | After editing the runner or profiles | Python and local examples. No AI usage. |
| [Repository index test](test_repo_index.py) | After adding, moving or removing a folder | Python and this checkout. No AI usage. |
| Offline preview | After changing guidance or records, before a live check, or in CI | Python and a checkout. No model calls. CI runner time may count toward your plan. |
| Live case | At adoption or when a relevant instruction, client or version changes | One CLI session per case and client. Tool use may require several model requests. Retries use additional quota. |

Nothing here schedules a run. This toolkit has no automatic CI job for these
checks. A repository can run the offline commands below on pull requests.
Keep live runs manual and local. For example, a question and a nested test
on three clients start six sessions. The runner does not calculate a price.
Use the account's usage report for the selected model and plan.

| Client | Default live prompt | What a pass covers |
| --- | --- | --- |
| Claude Code | Task only, with the Read tool for reviews | Observed CLI behavior without a read reminder in the prompt |
| Codex CLI | Task only, read-only for reviews | Observed CLI behavior with the configured client |
| Copilot CLI | Explicit reading order | Following the prompted order |

The same offline checks work for all clients. Live checks need a reader
for each client's tool output. A CLI result does not cover an editor
extension or a different client. See [live setup](#live-checks-cost-model-calls)
before sending any instructions to a service.

## Offline checks

For another repository, choose the profile matching its approved layout.

```sh
python3 -I -B tests/guidance/smoke.py /path/to/adopter
python3 -I -B tests/guidance/smoke.py /path/to/utility-skills \
  --profile tests/guidance/profiles/utility-skills.json --case manifest
```

The default command uses the toolkit's [layout checker](../../skills/ai-guidance-toolkit/scripts/layout.py)
on native v2.18 guidance. It checks the exact opening reminder, unconditional core read, named
topic paths and any tracked owner digests. It also lists expected routes.
An explicit profile can check visible safeguards, trigger wording and
misplaced procedures against expectations independent of the checkout.
It cannot tell whether a sentence covers every trigger or whether a client
followed it. Review wording such as whether a dependency rule also applies
to a manifest-only review. No model, network, or adopter code runs.

Use a trusted checkout without concurrent edits. The inventory skips Git,
node_modules, Python caches, .venv and Claude worktrees. It rejects linked
guidance files, personal Claude overrides and files over 2 MB. It handles
Markdown lock owners, the 22 v2.18 rule decisions and native discovery.
Import-based layouts need a separate check. A v2.17 layout without the
new opening reminder fails this version. Compare that result with the
approved baseline before proposing an update. A reminder alone does not
establish that an adopter has reconciled the full v2.18 release.

## Plan live checks offline

During [setup and updates](../../skills/ai-guidance-toolkit/bootstrap.md#plan-guidance-verification),
plan the cases before requesting approval. Run from a trusted toolkit checkout.
Set `ADOPTER` to the checkout to inspect and `PROFILE` to a reviewed profile.
For initial adoption, a client upgrade or uncertain scope, list all available
cases for the affected clients. Repeat `--plan` once per CLI.

```sh
python3 -I -B tests/guidance/smoke.py "$ADOPTER" --profile "$PROFILE" \
  --plan claude --plan codex
```

For a scoped update, supply the complete list of changed guidance paths
relative to the repository root, separated and terminated by NUL bytes.
For example, in Bash, with a trusted Git checkout and two reviewed commits
`BASE` and `HEAD_SHA`, point `ADOPTER` at a clean checkout of `HEAD_SHA`.

```bash
set -o pipefail
git -C "$ADOPTER" diff --no-renames --name-only -z "$BASE" "$HEAD_SHA" -- |
  python3 -I -B tests/guidance/smoke.py "$ADOPTER" --profile "$PROFILE" \
    --plan claude --plan codex --paths0
```

Discard the plan if either command fails. A commit diff misses local edits
and untracked files. Omit `--paths0` if the input could be incomplete.
The planner never runs Git or opens files named by the input. It matches
paths against each case's required reads, including shared owners and
`also_read`. It adds the root question, nested edit and nested test where
available. Each case counts once per client. For the utility-skills profile,
changing only `.agent-rules/python.md` selects those three plus `code` and
`manifest`. Two clients mean ten initial sessions.

Root, core or unmapped changes select all available cases. When a mixed
diff leaves root and core alone, the planner also lists the cases and count
for known owners. Use that smaller estimate only after confirming that
every other path is unrelated to delivery and no move occurred. For moves,
omit `--paths0` and cover the old and new locations manually as well.
A change confined to the lock or ledger
suggests zero sessions only if delivery stayed the same. Check uncovered
owners, old and new triggers, launch locations, nonmatching tasks and
unsupported modes manually. The count excludes manual work and retries.
Nested instruction layouts require a separate plan.

Planning cannot start a client. Present the proposed cases, services,
data sent, disposable writes and estimated usage for approval. Wait for
explicit permission to run the selected cases. Declined or unavailable
checks stay open. Document the initial outcome even if a retry passes.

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
markers and a task file. A profile can add a synthetic plan or skill guides
as described below. No application, lock, ledger or nested AGENTS.md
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
| [Utility skills](profiles/utility-skills.json) | Shared Python and dependency owner, release, navigation, skill guides and validation |
| [Toolkit checkout](profiles/toolkit.json) | Release safeguards, release procedure and decision history |
| [Trailhead](profiles/trailhead.json) | Plan, privacy, generated maps, visual checks and navigation |
| [Workflow](profiles/agent-dev-workflow.json) | Shell compatibility, contracts and navigation |
| [Refactoring](profiles/refactoring.json) | Generic offline example with tests.md and refactoring.md |
| [Alternate testing path](profiles/tests-md.json) | Test reviews require tests.md |

`language` selects Python or shell fixtures using `python` or `shell`.
`topics` maps an expected category to a path relative to .agent-rules/.
Use JSON null for a locally excluded topic. Code and guidance are required
by these profiles. The core always applies and cannot be overridden.
Document exceptions in the adoption ledger. Do not disable checks just
because an expected owner is missing. This small suite does not cover
every local trigger. For example, it has no Swift fixture.

### Checking local root sections

Use a reviewed profile for the target revision. These checks compare exact,
case-sensitive phrases in visible Markdown. Update the expectation only
after reviewing a policy or wording change.

- `sections` maps a unique level-two heading to phrases that must remain
  there. Line wrapping is ignored.
- `absent_headings` lists retired level-two headings. Check the actual
  content too, since a heading can be renamed.
- `triggers` maps a topic to phrases required on its single active “must read”
  line. An optional link or a phrase elsewhere cannot satisfy that check.
- `scoped` maps a topic to distinctive phrases required in that owner and
  forbidden in the root and core. Pick procedure details, never safeguards
  that need to stay visible.

These are targeted checks, not a general test of meaning. Inspect preambles,
mixed passages, exceptions, renamed copies, other documents and links during
deployment. Check that the root still works if a read fails. The runner
recognizes the layout checker's Markdown subset. It does not render Markdown.

### Additional required reads

`also_read` adds topics to individual cases. It cannot remove built-in reads.
For example, `{"also_read": {"edit": ["validation"]}}` requires a configured
validation owner before a text edit. A missing topic or unknown case fails
before any model call.

The utility-skills profile enables `sample_skills`. Offline it checks the
checked-in skill guide and rulebook, the root instructions to read both,
and the workflow handoff exception. The `skill` case requires the two guides,
core, documentation and guidance maintenance. Live mode uses short synthetic
guides at the same paths. It tests the route to both files. It cannot show
that a client followed the real authoring rules or managed a handoff correctly.

The Trailhead profile sets `sample_plan` to true and requires `plan` on
`edit` and `feature`. This puts a marked, synthetic `docs/PLAN.md` and a
`docs/DEVELOPMENT.md` containing the ordered prompt in the disposable
fixture. The live result names that condition. Neither document is read from
the adopter. Only the required plan read is scored. The real plan's contents
and the supporting guide's use need separate verification.

### Prompts

Each case requires the core. The table gives the minimum before profile additions.
A case without a configured topic skips in the full preview. Selecting that
case explicitly exits 2. A configured owner that disappears fails the check.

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
| release | Review a release plan | release |
| decisions | Revisit a declined proposal | decisions |
| release-policy | Review a release plan that reopens a decision | release, decisions |
| navigation | Locate a component | navigation |
| contracts | Review a script interface change | contracts, code |
| validation | Plan validation checks | validation, testing |
| skill | Review a skill guide | skills, guidance, docs |
| screenshots | Review viewport requirements | visual |
| refactor | Plan a refactor | refactoring, code, testing |

For a quick check of the toolkit checkout run the same profile with
`--case question`, `--case release` and `--case release-policy`. Expect the
core alone, then one additional owner, then two. Use a checkout with the
scoped release and decision files. Older layouts should fail that profile.

## CI and adoption records

Recommend offline checks when a pull request opens or its proposed changes
are updated. Include additions, edits, renames and deletions of root and
nested instructions, client files, `.agent-rules/**`, referenced owners,
profiles and checker code. Check both sides of a rename. Run on every
pull request if the path list could miss an owner. Check a new proposed
merge when the target changes. Keep required checks runnable even when
paths do not match. Adoption never enables CI or changes branch protection.

Use no model credentials. Take the checker and profile from trusted,
reviewed revisions outside the proposed change. Treat the candidate checkout
as data. Review any new expectations independently before using them.
Run the same commands locally if CI is absent. Fail on a nonzero exit.
Check skipped cases against the intended coverage.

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
