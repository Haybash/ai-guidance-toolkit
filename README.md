# AI Guidance Toolkit

*Repository organization and coding practices for AI-assisted development*

**Author:** Aneez Bashorun.

AI Guidance Toolkit is a **versioned rules-and-workflow bundle** for guiding
AI-assisted repository organization, structure and coding best practices. Its
primary purpose is development guidance, not deployment. The bootstrap, agent
delivery guidance, optional assessment and version tracking support adapting and
maintaining those rules in a particular repository.

## What this toolkit does

- **Define development guidance:** [rules](skills/ai-guidance-toolkit/bootstrap.md#rule-catalog--adapt-do-not-paste-wholesale)
   for maintainable code, repository organization, documentation, testing and security.
- **Adapt guidance to each repository:** [the bootstrap](skills/ai-guidance-toolkit/bootstrap.md) respects
   existing conventions, tooling, contracts and approved policies.
- **Make guidance usable by coding agents:** [agent-delivery guidance](#agent-selection-not-model-selection)
   helps select concise instructions through the intended client's supported mechanisms.
- **Optionally assess adherence:** [the assessment workflow](skills/ai-guidance-toolkit/remediation.md)
   identifies gaps and proposes prioritized, bounded improvements; implementation
   requires separate approval.
- **Maintain guidance over time:** [version tracking](skills/ai-guidance-toolkit/versioning.md),
   [verifiable releases](skills/ai-guidance-toolkit/versioning.md#release-identity-and-verification)
   and a lock file in each target make updates work like package updates,
   without overwriting approved local decisions.

These resources provide guidance and workflows—not automated enforcement or
automatic application changes. This list is an overview, not another rulebook.

## Purpose and scope

Use the toolkit to establish evidence-based authoring rules, respect appropriate
module/documentation ownership and guide changes within agreed scope. Adapt to
existing contracts and conventions rather than imposing a fixed layout,
framework, coding agent or compulsory reorganization.

General principles cover design/reuse, architecture, test integrity, security,
documentation, approval and human accountability. The **language-specific rules
and bootstrap currently target Python repositories**; the broader name does not
make those clauses universal or add support for other languages automatically.

This is a documentation-and-workflow toolkit, not an executable application,
installable Python distribution, application scaffold or enforcement system.
It is packaged as an on-demand agent skill in
[skills/ai-guidance-toolkit/](skills/ai-guidance-toolkit/), where
[SKILL.md](skills/ai-guidance-toolkit/SKILL.md) starts the bootstrap. Each
release is a git tag, and its CHECKSUMS file lets any installed copy prove which
release it is. Downloading or cloning these documents installs nothing; see
[install the skill](#install-the-skill).

## Authorship and licensing

The kit is licensed under [MIT No Attribution (MIT-0)](LICENSE); the skill
folder carries an identical copy, so installed copies include it. MIT-0 does not
require keeping the copyright or license notice, so guidance adapted into a
target repository needs no attribution. The author attribution applies to this
guidance kit, not to target repositories or their software.

## Recommended approach

Install the kit once as a personal agent skill and run it in each target
repository. The skill only starts [the self-contained bootstrap](skills/ai-guidance-toolkit/bootstrap.md),
which stays the single workflow owner. The bootstrap audits the target, maps each
portable rule group to existing owners, clarifies material unknowns, proposes
minimal changes and applies only authorized guidance. Its content is
agent-neutral; the generated entry points are agent-aware. For a client without
skill support, paste or attach the bootstrap instead.

Keep this toolkit outside target repositories: install it as a personal skill,
never as a project skill inside a target. The bootstrap needs no companion,
network access, installed skill or script to express/adapt its rules. Verified
release tracking and selective updates explicitly load the
[manifest](skills/ai-guidance-toolkit/release.json) and [versioning workflow](skills/ai-guidance-toolkit/versioning.md); the optional
remediation phase explicitly loads its separate workflow.
Verifying current client behavior may need official documentation or user-supplied
facts. Do not install this full bootstrap as always-on project instructions.

## Install the skill

The skill is the folder [skills/ai-guidance-toolkit/](skills/ai-guidance-toolkit/):
[SKILL.md](skills/ai-guidance-toolkit/SKILL.md) and the files it reads. Install
it once per machine as a **personal** skill, from a release tag. Nothing is added
to any target repository or to your agent settings. The two methods below are
equal; each run verifies the installed copy's release itself, against its
[CHECKSUMS](skills/ai-guidance-toolkit/CHECKSUMS) file or its git tag. Replace
`vX.Y.Z` with a release from the [changelog](skills/ai-guidance-toolkit/CHANGELOG.md).

**With the `skills` command.** Needs Node.js 22.20 or later and git installed;
the command runs git itself, so you type no git commands:

```sh
npx skills@1.7.4 add Haybash/ai-guidance-toolkit#vX.Y.Z -g
```

`-g` installs for your user instead of the current project. The command asks
which clients to set up; name them instead with `-a`, for example
`-a claude-code -a codex -a github-copilot`, and add `-y` to skip its prompts.
A global install puts the kit in `~/.agents/skills/`, which Codex and Copilot
CLI read, and links Claude Code's `~/.claude/skills/` to it; add `--copy` to
copy instead, for example where symlinks are unavailable. VS Code's Copilot
agent reads only `~/.copilot/skills/`, so VS Code users also run:

```sh
mkdir -p ~/.copilot/skills && ln -s ~/.agents/skills/ai-guidance-toolkit ~/.copilot/skills/ai-guidance-toolkit
```

or copy the folder there where symlinks are unavailable. The version after
`skills@` pins the installer itself; a newer one works too.

**With git.**

1. Clone the repository outside any target repository and check out a release
   tag:

   ```sh
   git clone https://github.com/Haybash/ai-guidance-toolkit.git ~/src/ai-guidance-toolkit
   git -C ~/src/ai-guidance-toolkit checkout vX.Y.Z
   ```

   Any location works; `~/src` is an example. A branch or a modified clone is
   unreleased and suits only labeled previews. Releases before 2.0.0 use a
   different layout; follow the README of the release you install.

2. Link the clone's skill folder into the personal skills folder of each client
   you use:

   | Client | Personal skills folder |
   | --- | --- |
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.agents/skills/` |
   | Copilot CLI | `~/.copilot/skills/` or `~/.agents/skills/` |
   | VS Code | `~/.copilot/skills/` |

   ```sh
   mkdir -p ~/.claude/skills ~/.agents/skills ~/.copilot/skills
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.claude/skills/ai-guidance-toolkit
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.agents/skills/ai-guidance-toolkit
   ln -s ~/src/ai-guidance-toolkit/skills/ai-guidance-toolkit ~/.copilot/skills/ai-guidance-toolkit
   ```

   These three links cover Claude Code, Codex, Copilot CLI and VS Code. For
   another client, check its documentation for a personal skills folder; if it
   has none, use the paste method.

Then start a new session and confirm the skill is listed: type `/` in Claude
Code or VS Code, or use `/skills` in Codex.

The skill is meant to run only when you call it. Claude Code, VS Code and Cursor
document honoring `disable-model-invocation` in SKILL.md, and Codex honors
[agents/openai.yaml](skills/ai-guidance-toolkit/agents/openai.yaml); there, an ordinary coding task does
not start a setup or audit run. Copilot CLI's documentation does not list that
setting, so it may choose the skill from its description, and other clients
that read `~/.agents/skills/` may do the same. In those clients the skill's
narrow description, which limits it to explicit requests, is the only guard:
decline a start you did not ask for.

Install notes:

- Without Node.js or git, download the release tag's source archive, then copy
  its `skills/ai-guidance-toolkit` folder into each client's personal skills
  folder. Runs verify that copy against CHECKSUMS too.
- A shallow clone of the tag works: updates read earlier rule texts from the
  release's [rule-history.md](skills/ai-guidance-toolkit/rule-history.md), not
  from older tags.
- On Windows, creating symlinks needs Developer Mode or administrator rights;
  without them, use `--copy` or copy the skill folder into each client's skills
  folder.
- The `skills` command sends anonymous usage telemetry unless
  `DISABLE_TELEMETRY=1` is set.
- Claude Code may ask permission for the hashing or git commands the skill runs
  in the kit folder. If none can run, the run is labeled unverified.

**Update:** read the new release's
[changelog](skills/ai-guidance-toolkit/CHANGELOG.md) entry and install its tag the
same way: `npx skills@1.7.4 add Haybash/ai-guidance-toolkit#vX.Y.Z -g` again, or
`git -C ~/src/ai-guidance-toolkit fetch --tags` and check out the new tag. Then
run the skill in each target repository, as in the quick start. Where the target
has a lock file, the run is an [update](#version-tracking-and-selective-updates):
it first reports which rules have newer revisions, then reconciles only those.
Installing a release changes no target repository by itself. **Remove:**
uninstall with the same tool (`npx skills remove ai-guidance-toolkit`) and
delete any VS Code link you added, or delete the links.

## Quick start

1. [Install the skill](#install-the-skill) once, then open the **target**
   repository in an approved agent with repository file access. Do not run
   against whichever workspace happens to be open accidentally.
2. Run the skill with any inputs, for example `/ai-guidance-toolkit MODE=propose`
   (in Codex, `$ai-guidance-toolkit MODE=propose`). Without skill support, paste
   the entire [bootstrap](skills/ai-guidance-toolkit/bootstrap.md), or attach it and explicitly ask the
   agent to read the whole file and perform the workflow. A bare attachment/link
   is not assurance that the agent used it. For tracked deployment that way, use
   the [sample deployment prompt](#sample-deployment-prompt) below.
3. Supply any known optional inputs. None require credentials:
   - Target root (`TARGET_ROOT`): \<TARGET_REPOSITORY_ROOT\> if the workspace is
     ambiguous.
   - Mode (`MODE`): **propose** (default), **audit**, or **apply**.
   - Remediation (`REMEDIATION`): **off** (default), **audit**, or **plan**.
   - Intended agents (`TARGET_AGENTS`): \<CLIENTS_AND_USAGE_MODES\>; include
     versions if known.
   - Existing guide (`GUIDANCE_OWNER`) and policy (`POLICY_SOURCES`):
     \<GUIDE_LOCATION\>, \<APPROVED_POLICY_REFERENCE\> if known.
   - Work item (`WORK_ITEM`) and exceptions (`APPROVED_EXCEPTIONS`):
     \<OPTIONAL_REQUIREMENTS\>, \<APPROVED_EXCEPTIONS\>.
   - Kit source: the installed skill's folder, or \<GUIDANCE_KIT_ROOT\> (the
     skill folder) when pasting; always separate from the target repository. Use
     a released copy: a modified or development copy is unreleased and suits
     only clearly labeled previews
     ([release verification](skills/ai-guidance-toolkit/versioning.md#release-identity-and-verification)).
     For tracked adoption, the run verifies the release its manifest declares
     (`SOURCE_RELEASE`), or supply an exact approved release explicitly. Make
     required kit resources accessible or explicitly attach them.
4. Review the evidence, applicability decisions, ownership and proposed files.
   Answer material questions, then approve the proposed guidance edits. One prompt
   can continue through these phases in the same conversation.
5. Review the resulting diff and reported checks. In a fresh approved session,
   verify instruction loading using a safe read-only representative task for each
   intended client—not project execution or runtime validation. Commit through
   the repository's normal human review process.

**For a read-only guidance review:** choose `MODE=audit`.
**For fewer interactions:** choose `MODE=apply` explicitly; the agent may make
unambiguous guidance-only edits after discovery but must still ask about policy
conflicts or material unknowns. Apply does not authorize new tools, application
refactoring, CI changes or publishing.
For every `MODE` and `REMEDIATION` pairing with example prompts, see
[mode and remediation combinations](#mode-and-remediation-combinations).

No input preparation is required when the repository and clients are clear.
Unresolved policy or agent choices are questions, not blanks the agent may guess.
The generated project guidance should resolve target facts; the portable
bootstrap itself deliberately contains placeholders.

### Sample deployment prompt

For a client without skill support, give the agent access to both folders,
replace the two location placeholders and paste this. The kit's source folder is
the skill folder, `skills/ai-guidance-toolkit` in a clone or download:

```text
Use AI Guidance Toolkit on a target repository.

Guidance-kit source folder: <GUIDANCE_KIT_ROOT>
Deployment target repository: <TARGET_REPOSITORY_ROOT>
MODE=propose
REMEDIATION=off

Read SKILL.md in the source folder in full and follow it, with the source folder
as the kit folder and the deployment target as the target. Keep the two separate.
```

SKILL.md then directs the run exactly as the installed skill would: which kit
files to read, how to resolve their links and how to verify the release. The
prompt names no release on purpose: the kit folder's verified release decides
it, and the run reports and pins that release and its CHECKSUMS digest, with the
tag and commit for a clone. These labels supply locations
for this run only; they do not configure a client, register a command or grant
file permissions.

### When the kit folder is inaccessible

An agent can read only the locations its client allows; a folder an IDE can
open may be out of reach for a CLI sandbox or cloud agent. Then attach the files
instead, and say which kit they come from. Copying only the bootstrap into the
target breaks its links to the other kit files.

| Task | Files to attach |
| --- | --- |
| Untracked proposal | The bootstrap; no verified release or adoption claim |
| Tracked setup | Bootstrap, manifest, versioning workflow and CHECKSUMS, plus the release's CHECKSUMS digest from a trusted source, such as its tag message, so the agent can check each attached file against them |
| Selective update | As tracked setup, plus the rule history |
| Adherence audit or plan | The remediation workflow and the target's approved rules |

If the client cannot verify the release, report that limit; do not replace
verification with an agent's assurance. An untracked proposal is still possible,
but it is not a tracked deployment. Nothing is extracted into the target or
installed. Attaching the remediation workflow does not opt into it; its default
remains off.

### What "not always-on" means

**Always-on instructions** are project guidance that a supported client routinely
loads for ordinary coding tasks, without a separate setup invocation. The exact
discovery/scope is client-dependent; a native filename alone does not prove it
loads. Those instructions should contain the target repository's concise,
applicable authoring decisions and links to its detailed owners.

The full kit is an **on-demand maintenance workflow**: inspect a repository,
propose/adapt rules, reconcile releases and optionally plan remediation. Do not
paste/import its full contents into the native always-on entry point, or configure
every coding session to load the whole kit. That wastes context and can turn an
ordinary feature request into an unintended setup/audit/update task.

This does **not** mean omitting rules from everyday development. The generated
guidance works in [three layers](skills/ai-guidance-toolkit/bootstrap.md#deliver-rules-in-layers): an
always-on core with the essential scope, test-integrity, safety,
validation/reporting and documentation-ownership decisions; file-scoped rules
that load when the agent works on matching files, such as Python, tests or docs;
and optional task-triggered detail the agent pulls in for a matching task. Each
task gets the rules that apply to it, without being asked and without every rule
in context. Keep the lock file, ledger and setup/remediation procedures outside
routine automatic context. The target guidance remains in effect after
deployment; the setup prompt need not run again for every code change.

## Version tracking and selective updates

The public name and folder name are **AI Guidance Toolkit**; the current source
identifier is `ai-guidance-toolkit`. **1.0.0 was the first production release**:
it began with eighteen rules, four components and the metadata schema, all at
revision 1. Later changes follow the versioning process below;
[release.json](skills/ai-guidance-toolkit/release.json) records the current release and revisions, and the
[changelog](skills/ai-guidance-toolkit/CHANGELOG.md) records what changed in each release.

Production is the maintainer's release designation, not evidence of target
adoption, client loading or application adherence; this repository does not
record target deployments. Every deployment still requires repository-specific
review, approved decisions and the applicable validation.

The [release manifest](skills/ai-guidance-toolkit/release.json) is the single owner of the kit release,
per-rule revisions and workflow/component revisions. The
[versioning workflow](skills/ai-guidance-toolkit/versioning.md) owns the revision conventions, release
verification, the target lock file and ledger, and three-way reconciliation; the
[changelog](skills/ai-guidance-toolkit/CHANGELOG.md) owns the release history.
Release tags preserve each release's exact files, and each release's CHECKSUMS
lets an installed copy prove which release it is. Earlier rule texts ship in
the release's [rule history](skills/ai-guidance-toolkit/rule-history.md) as
comparison evidence, not competing live rulebooks.

For the first deployment, use a verified release, adapt applicable rules and
record authorized decisions in the target: a lock file
(`ai-guidance.lock.json`) at its root for revisions, dispositions, owners and
digests, and a small ledger section at an existing owner for reasons, approvals
and exceptions. Do not mark rules adopted merely because the toolkit or target
guidance exists.

For a later update, install the requested release and run the skill in the
target, beginning in propose mode. Like a package manager's outdated check, the
run first reports, per rule, the revision in the target's lock file against the
one in the new release, and whether local guidance changed since its review. It
reads each rule's earlier text from the release's rule history, so it needs
no git or network access. The agent then compares previous source, new source
and actual local guidance, proposes only relevant owner/summary changes and
preserves local variations. Approve the bounded guidance changes before apply;
the lock file advances only for rules actually reconciled. No updater, recurring
automation or new application gate is installed. Existing metadata alone never
supplies approval.

Partial adoption is supported: "checked against release X" is different from
"all applicable changes adopted." Missing baselines, changed local content,
deferred revisions and integrity limits are explicit, not silently overwritten.
An editorial or workflow-only release does not require rewriting every rule.
Matching versions do not prove application adherence or authorize remediation.
Ordinary untracked proposals remain possible when release resources are missing;
do not present them as a verified deployment.

## Optional adherence audit and remediation planning

After rules are approved, opt into the
[adherence and remediation workflow](skills/ai-guidance-toolkit/remediation.md). Its distinct purpose is to
assess existing code/process evidence and plan strategic improvements—not to
define another rulebook or automatically modernize the application.

| Selection | Result | Authority |
| --- | --- | --- |
| `REMEDIATION=off` | Existing guidance-setup behavior; default | No adherence audit or application remediation |
| `REMEDIATION=audit` | Per-rule/clause assessment, inspection scope, evidence, gaps/unknowns and candidate responses | Read-only; no project-code/test execution or file edits, apart from an assessment record you approve saving |
| `REMEDIATION=plan` | Audit plus prioritized candidates, separate risk/value analysis, rule-impact summary and bounded implementation batches | Read-only; a plan does not authorize implementation |
| Later explicit batch approval | Smallest approved implementation and validation under the separate execution contract | Only the named reviewed plan; no automatic next batch or broad cleanup |

Start with the same bootstrap and supply the desired `REMEDIATION` value. Optional
Phase 6 explicitly reads the companion; if the agent cannot access it, attach or
paste it. Otherwise the phase is reported as not performed. Guidance `MODE=apply`
remains guidance-only regardless of the remediation setting.

For an already-governed repository, invoke the companion directly with approved
rule sources and target scope; there is no need to regenerate guidance. If only
draft rules exist, obtain approval first. No copy of the portable rule catalog is
needed in the companion or in a new report file.

Assessment accounts for every applicable rule and uninspected clauses, without
equating sampling with full compliance. Process rules may need authorized history
or review evidence; source code alone cannot prove prior approval or disclosure.
Missing evidence is neither a pass nor a confirmed gap.

Plans rank concrete changes by benefit/urgency and invasiveness separately,
including consumers/contracts, packaging, validation readiness, reversibility,
effort, dependencies and confidence. The rule-impact summary highlights where
the largest changes would fall; rule groups do not have universal risk ratings.
Plans consider investigation, localized fixes, deferral, exceptions and improving
only touched code—not a compulsory whole-repository reorganization.

The companion also defines safeguards for a later separately approved execution:
baseline recheck, existing checks, narrow batches, test integrity, stop conditions,
bounded rollback preserving local work and reassessment. No remediation has been
performed merely by creating or loading this kit. Reports stay in the conversation
unless an artifact is separately requested. A compact
[assessment record](skills/ai-guidance-toolkit/remediation.md#assessment-record), saved next to the ledger
only with your approval, lets a later run confirm what was assessed, with which
kit release and rules, and what happened to each finding; that run then
reassesses only what changed. Commits that fix approved findings can carry
`Remediation-Finding` and `Guidance-Kit` trailers linking them to the record.
These are agent instructions, not deterministic enforcement or a new tool/gate.

## Mode and remediation combinations

A quick reference for choosing settings. It summarizes the
[bootstrap inputs](skills/ai-guidance-toolkit/bootstrap.md#optional-inputs) and the
[remediation invocation](skills/ai-guidance-toolkit/remediation.md#invocation-and-authority), which remain
the authoritative definitions. Two independent settings apply:

| Setting | Options | Default | Controls |
| --- | --- | --- | --- |
| `MODE` | audit, propose, apply | propose | Guidance files. Only apply writes, and only guidance/documentation; the one exception is an assessment record you approve saving |
| `REMEDIATION` | off, audit, plan | off from the bootstrap; audit when remediation is run directly | Assessment of existing code against **approved** rules. Read-only, apart from an assessment record you approve saving |

Remediation assesses only approved rules. With `MODE=audit` or `propose`, nothing
new is approved in that run, so on a repository without approved rules Phase 6
returns the required decisions instead of findings. With `MODE=apply`, guidance
applied and validated in that run counts as approved for the assessment, and the
findings say they rest on guidance not yet human-reviewed.

### Bootstrap combinations

| # | MODE | REMEDIATION | Result | Typical use |
| --- | --- | --- | --- | --- |
| 1 | audit | off | Report current guidance state | What guidance exists? |
| 2 | audit | audit | Report guidance; assess code against existing approved rules | Health check of an already-governed repository |
| 3 | audit | plan | As 2, plus ranked remediation batches | Full review of an already-governed repository, read-only apart from an approved assessment record |
| 4 | propose | off | Report and design guidance changes; no edits | Normal first step (both defaults) |
| 5 | propose | audit | Propose changes; assess code against existing approved rules; proposals stay pending | Revise rules while seeing current adherence |
| 6 | propose | plan | As 5, plus ranked remediation batches | As 5, with a plan |
| 7 | apply | off | Write approved guidance only (and, for verified tracked adoption, the lock file and ledger) | Normal second step after approving 4 |
| 8 | apply | audit | Write guidance, then assess code against the newly approved rules | Setup and adherence check in one run |
| 9 | apply | plan | As 8, plus ranked remediation batches | Most complete single run |

No combination edits application code, runs project tests or authorizes
implementation. Fixing code is always a separate, explicitly approved request.

### Direct remediation (approved rules already exist)

| # | Invocation | REMEDIATION | Result |
| --- | --- | --- | --- |
| 10 | remediation workflow | audit (default; need not be stated) | Per-rule findings, coverage, gaps/unknowns and candidate responses |
| 11 | remediation workflow | plan (must be stated) | As 10, plus ranked, dependency-aware batches |

### Example prompts

With the skill, put the settings after the command, for example
`/ai-guidance-toolkit MODE=apply REMEDIATION=plan`. Without it, start from the
[sample deployment prompt](#sample-deployment-prompt) and change only its `MODE`
and `REMEDIATION` lines. The fragments below are shorthand for those settings,
not replacements for the source-verification steps.

| # | Setting lines or request |
| --- | --- |
| 1 | `MODE=audit` and `REMEDIATION=off` |
| 4 | `MODE=propose` and `REMEDIATION=off` (the sample as written) |
| 7 | After reviewing 4 in the same conversation: "Approved, apply the proposal." |
| 9 | `MODE=apply` and `REMEDIATION=plan` |
| 10 | "Run the AI Guidance Toolkit remediation workflow on \<TARGET_REPOSITORY_ROOT\> using its approved rules." |
| 11 | As 10, adding `REMEDIATION=plan` |

The skill finds [remediation.md](skills/ai-guidance-toolkit/remediation.md) in its own folder. Without the
skill, make it accessible or attach it for 2, 3, 5, 6, 8, 9, 10 and 11; a link
alone does not load it.

### Common paths

- **New repository, step by step:** 4 → approve → 7 → 10 or 11.
- **New repository, one run:** 9.
- **Existing approved rules, code check only:** 10 or 11.
- **New toolkit release:** 4 with the requested `SOURCE_RELEASE` → approve → 7,
  following the [versioning workflow](skills/ai-guidance-toolkit/versioning.md#reconciliation-procedure);
  optionally 10 afterwards.

## Deployment options, ranked

Ranking favors portability, low maintenance and evidence-based adaptation for
existing Python projects. It is not a claim that one method fits every team.

| Rank | Option | Advantages | Trade-offs / best fit |
| --- | --- | --- | --- |
| **1 — delivered** | Personal agent skill that starts the bootstrap | One command to install, or a source archive without Node.js or git; one command per run; the agent finds the kit's companion files itself; nothing loads until called; one SKILL.md format shared by many clients; inspects rather than imposing a layout | Skill support and invocation still differ by client and version; the `skills` command needs Node.js and git; agent execution is nondeterministic; audit consumes context. Best default where the intended clients support skills. |
| **2 — delivered** | The same bootstrap, pasted or explicitly attached | Works with any capable approved coding agent; self-contained; no installation/dependencies | Each run needs the full prompt, and tracked runs need the kit's location and resources supplied by hand. Best for clients without skill support. |
| **3** | A client's plugin marketplace, such as Claude Code's, pointing at a release tag | Install and update from inside the client | Client-specific; adds a manifest to maintain and its own trust review. Best when most users share one client. |
| **4** | Versioned template repository or generator | Reviewable releases; consistent fleet distribution; deterministic structure checks are possible | Static scaffolds do not infer correct local policy; generated copies drift; a generator adds code, updates and tests. Best for an organization intentionally funding central maintenance. |
| **5** | Manually copy a checklist/document skeleton | Easy to inspect; works offline without an agent; no integration required | Most manual work, omissions and stale copies; weak repository discovery unless the maintainer performs it. Best where automation or file-editing agents are unavailable. |

Options 1 and 2 are delivered here, with passive release tracking through
release tags, CHECKSUMS and each target's lock file. Downloading or cloning the
kit installs nothing: the skill is installed only
when you follow [install the skill](#install-the-skill), and no hook, generator,
repository entry point or editor/global setting is installed or changed. Options
3–5 are deployment alternatives, not prerequisites or hidden next steps.

Install the skill at user level, never as a project skill inside a target
repository: that would put the whole kit into the target, against the
[recommended approach](#recommended-approach). Keep SKILL.md a thin launcher that
reads the maintained bootstrap, leaving the full workflow in one owner. Avoid
hard-coding a model, private absolute path or global policy into a shared
install. Verify each intended client's skill support before relying on it.

## What should be generated in a target repository?

Usually the smallest useful result is:

- An existing contributor guide or appropriately justified section/file owning
  detailed authoring rules.
- A short native instruction entry point, or one shared entry point with only
  necessary client adapters.
- A direct link from existing contributor/overview navigation.
- File-scoped rules for Python, tests, packaging and documentation where the
  client supports them, and optional task-triggered skills or rules, following
  the [layered delivery](skills/ai-guidance-toolkit/bootstrap.md#deliver-rules-in-layers) plan.
- For verified tracked adoption, the lock file at the repository root and a
  compact ledger section at an existing owner—not another rulebook.

These are responsibilities, **not fixed application-specific paths**. A small
project may need only two existing files updated. Existing setup/validation
procedures, command examples and configuration remain with their current owners.
The discovery report and rule-coverage table normally stay in the conversation.

### Agent selection, not model selection

Delivery depends on the client and how it is used, not on the model. The
bootstrap's [Phase 3](skills/ai-guidance-toolkit/bootstrap.md#phase-3--select-delivery-for-the-actual-agents)
owns the per-client choices for Claude Code, Codex, Copilot, Cursor and
Antigravity: their native files, how each loads the
[three layers](skills/ai-guidance-toolkit/bootstrap.md#deliver-rules-in-layers), and their limits. In short,
prefer one shared AGENTS.md for the core, with thin adapters only where a client
verifiably needs them. An import loads content where the client supports it; a
link alone does not, and neither should pull every document into context.
Repository setup does not change personal or managed settings.

### Verification and evidence limits

The bootstrap's [Phase 5](skills/ai-guidance-toolkit/bootstrap.md#phase-5--validate-and-hand-off) owns
validation. It reports three kinds of evidence separately: the files' static
correctness, whether each intended client actually loads them (including the
file-scoped layer), and behavior in a fresh session on a safe read-only task.
None proves universal compliance, an agent saying it loaded a file is not
independent proof, and guidance does not replace human review, permissions or
existing CI. Unavailable checks are reported, not assumed.

## Rule coverage and adaptation

The [bootstrap's rule catalog](skills/ai-guidance-toolkit/bootstrap.md#rule-catalog--adapt-do-not-paste-wholesale)
is the single portable rule inventory. This table is navigation, not a second
policy definition. Each execution must explain every rule group's disposition.

| Groups | Coverage |
| --- | --- |
| [R01](skills/ai-guidance-toolkit/bootstrap.md#r01--evidence-and-existing-conventions)–[R04](skills/ai-guidance-toolkit/bootstrap.md#r04--architecture-ownership-and-public-contracts) | Evidence, proactive reuse, proportionate task-supporting refactoring within scope, approval before scope expansion, out-of-scope follow-ups, evidence-based handling of absent or harmful structure, searchable placement and naming, a deliberate layout for repositories without an established one, purposeful design, readable control flow and names, ownership, contracts, deliberate contract changes, contract docstrings kept in step with code, and comments only for reasons the code cannot show |
| [R05](skills/ai-guidance-toolkit/bootstrap.md#r05--explicit-error-handling)–[R08](skills/ai-guidance-toolkit/bootstrap.md#r08--compatibility-packaging-and-dependencies) | Python errors and single-boundary failure reporting, boundary validation, resources and trust-boundary security, verified typing, compatibility, packaging, dependencies and new-dependency vetting |
| [R09](skills/ai-guidance-toolkit/bootstrap.md#r09--meaningful-tests-of-behavior)–[R11](skills/ai-guidance-toolkit/bootstrap.md#r11--existing-validation-and-honest-evidence) | Observable outcomes, deterministic and isolated tests, contract-relevant negative checks, proportionate unit-level or suitable alternative coverage, characterization tests before refactoring untested behavior, failing-test and stored-output integrity, reviewed and targeted snapshot updates, no unjustified check suppressions, evidence-based failure attribution and actual validation evidence |
| [R12](skills/ai-guidance-toolkit/bootstrap.md#r12--secrets-artifacts-and-execution-safety)–[R13](skills/ai-guidance-toolkit/bootstrap.md#r13--external-references-and-supply-chain-boundaries) | Secrets, local files/artifacts, side effects, cleanup of what validation started, read-only reference research versus separately approved package acquisition/workflow activation, external-content trust and provenance |
| [R14](skills/ai-guidance-toolkit/bootstrap.md#r14--one-authoritative-documentation-owner-per-topic)–[R16](skills/ai-guidance-toolkit/bootstrap.md#r16--effective-agent-aware-instruction-delivery) | Documentation ownership/purpose/lifecycle, current behavior without change history, lean plain-language prose, no unrequested summary or report files, inline essentials and layered, client-aware delivery |
| [R17](skills/ai-guidance-toolkit/bootstrap.md#r17--organization-policy-and-human-accountability)–[R18](skills/ai-guidance-toolkit/bootstrap.md#r18--review-local-work-preservation-and-handoff) | Actual organizational policy, human responsibility, diff review including leftover debugging code and stale docstrings, local work and honest handoff |
| [R19](skills/ai-guidance-toolkit/bootstrap.md#r19--diagnostic-logging) | Diagnostic logging: useful safe context, standard severity levels, no noise or secrets, existing logger ownership and Python logger defaults |
| [R20](skills/ai-guidance-toolkit/bootstrap.md#r20--proportionate-browser-end-to-end-verification) | Browser end-to-end verification where a browser UI starts cheaply: headless checks of affected flows with the existing UI testing tool, one environment per task, screenshots only when needed, a few end-to-end tests for critical journeys, structural rather than pixel snapshots, and costly checks reported as not run |

Adaptation distinguishes safeguards from discovered repository facts and
conditional organization/client rules. It does not impose someone else's package
names, paths, credential examples, Python minimum, policy wording, test framework,
package manager or source layout. It adds no unrelated domain workflow, automatic
refactoring requirement, test-per-function or per-wrapper mandate,
repository-wide retrofit merely from guidance adoption, blanket new test category,
mandatory review template, coverage threshold or new tool/enforcement gate.
Existing approved requirements remain applicable; exclusions are not permission
to weaken stronger local standards.

Rerun the same bootstrap to reconcile changed facts, rules or supported agents,
using the versioning workflow for tracked updates. Preserve approved variations
and reuse owners rather than generating fresh copies. Review
guidance when public contracts, validation workflows, policies or client support
change; no new recurring automation is implied.

## References

Agent-delivery details were checked against these official sources on
2026-12-11, except Cursor's, last checked on 2026-11-16. Recheck the target's actual version/settings at deployment; current
web documentation may describe features unavailable in an installed client.

- [VS Code instruction formats, harnesses and inclusion](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- [GitHub feature-by-feature instruction support](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Copilot CLI discovery, imports and session refresh](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- [Claude Code memory, native imports and AGENTS.md conditions](https://code.claude.com/docs/en/memory)
- [Codex instruction discovery and working-directory chain](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Cursor rule types and AGENTS.md](https://cursor.com/docs/context/rules)
- [Antigravity rule locations and triggers](https://antigravity.google/docs/rules)

Skill packaging and installation details were checked against these official
sources on 2026-12-11, except Cursor's, last checked on 2026-11-16:

- [Agent Skills format specification](https://agentskills.io/specification)
- [Claude Code skills: locations, frontmatter and symlinks](https://code.claude.com/docs/en/skills)
- [Codex skills: locations, symlinks and implicit invocation](https://learn.chatgpt.com/docs/build-skills)
- [VS Code agent skills: locations and manual invocation](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [Copilot agent skills: project and personal locations](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
- [Copilot CLI skills: frontmatter fields](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-skills)
- [Cursor skills: locations and `disable-model-invocation`](https://cursor.com/docs/context/skills)

The `skills` command's sources, tag pinning (`owner/repo#ref`), flags and
copy-versus-link behavior were checked against its version 1.7.4 on 2026-11-13:

- [`skills` command reference](https://github.com/vercel-labs/skills/blob/v1.7.4/docs/commands.md)
