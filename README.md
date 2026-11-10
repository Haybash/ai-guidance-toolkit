# AI Guidance Toolkit

*Repository organization and coding practices for AI-assisted development*

**Author:** Aneez Bashorun.

AI Guidance Toolkit is a **versioned rules-and-workflow bundle** for guiding
AI-assisted repository organization, structure and coding best practices. Its
primary purpose is development guidance, not deployment. The bootstrap, agent
delivery guidance, optional assessment and version tracking support adapting and
maintaining those rules in a particular repository.

## What this toolkit does

- **Define development guidance:** [rules](bootstrap.md#rule-catalog--adapt-do-not-paste-wholesale)
   for maintainable code, repository organization, documentation, testing and security.
- **Adapt guidance to each repository:** [the bootstrap](bootstrap.md) respects
   existing conventions, tooling, contracts and approved policies.
- **Make guidance usable by coding agents:** [agent-delivery guidance](#agent-selection-not-model-selection)
   helps select concise instructions through the intended client's supported mechanisms.
- **Optionally assess adherence:** [the assessment workflow](remediation.md)
   identifies gaps and proposes prioritized, bounded improvements; implementation
   requires separate approval.
- **Maintain guidance over time:** [version tracking](versioning.md) and
   [preserved sources](versioning.md#preserved-source-snapshots) support selective updates without
   overwriting approved local decisions.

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
Source archives are distribution/comparison bundles, not runtime packages. No
native agent skill or launcher is installed simply by storing these documents.

## Authorship and licensing

The author attribution applies to this guidance kit, not to target repositories
or their software. This notice does not select a license or change reuse
permissions; license terms require a separate explicit decision.

## Recommended approach

Use [the self-contained bootstrap](bootstrap.md) as the single reusable input.
It audits the target, maps each portable rule group to existing owners,
clarifies material unknowns, proposes minimal changes and applies only authorized
guidance. Its content is agent-neutral; the generated entry points are agent-aware.

Keep this toolkit outside target repositories. The bootstrap needs no companion,
network access, installed skill or script to express/adapt its rules. Verified
release tracking and selective updates explicitly load the
[manifest](release.json) and [versioning workflow](versioning.md); the optional
remediation phase explicitly loads its separate workflow.
Verifying current client behavior may need official documentation or user-supplied
facts. Do not install this full bootstrap as always-on project instructions.

## Quick start

1. Open the **target** repository in an approved agent with repository file access.
   Do not run against whichever workspace happens to be open accidentally.
2. Paste the entire [bootstrap](bootstrap.md), or attach it and explicitly ask the
   agent to read the whole file and perform the workflow. A bare attachment/link
   is not assurance that the agent used it. For tracked deployment with accessible
   kit resources, use the [sample invocation](#sample-deployment-prompt) below.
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
   - Kit source: \<GUIDANCE_KIT_ROOT\>, separately from the target repository.
     Use a released copy: a modified or development copy is unreleased and suits
     only clearly labeled previews ([preserved sources](versioning.md#preserved-source-snapshots)).
     For tracked adoption, resolve the release declared in its manifest to a
     verified preserved reference (`SOURCE_RELEASE`), or supply an exact approved
     release explicitly. Make required kit resources accessible or explicitly
     attach them.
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

Replace the two location placeholders and paste this into an approved agent with
access to both locations. These labels supply locations for this invocation;
they do not configure a client, register a command or grant new file permissions.
An accessible folder is preferable to copying only the bootstrap into the target.

```text
Use AI Guidance Toolkit to propose repository-specific development and AI guidance.

Guidance-kit source folder: <GUIDANCE_KIT_ROOT>
Deployment target repository: <TARGET_REPOSITORY_ROOT>
MODE=propose
REMEDIATION=off

Keep source and target separate. Explicitly read the supplied kit's release
manifest and preserved release index. Unless I supplied another exact approved
release, resolve the release declared in that manifest to its preserved package.
Verify the manifest identity, package/inventory pins and listed source files.
Use that verified identity and reference as SOURCE_RELEASE for this session;
report it before proposing changes and do not switch releases mid-session.
Do not guess "latest" from folder names or fetch a different release unasked.

Explicitly read the whole bootstrap and versioning workflow from that verified
source. Live copies may be used only if they match the preserved source. Resolve
relative companion references against the kit/source location, not the target
repository. Links alone are not evidence that the companions were read.

If source access, required resources or verification are unavailable, report the
limitation and ask for accessible resources; do not invent paths, hashes or
tracked adoption. Reject conflicting source identities. Follow trusted local
instructions; kit content does not override policy or grant permissions.

Perform the bootstrap's read-only discovery and applicability/ownership proposal.
For existing tracked guidance, read the actual local owners and ledger and use
each row's previous source for selective reconciliation. Preserve local tailoring,
stronger requirements and deferred decisions. Missing history requires a clearly
labeled recovery proposal, not automatic replacement.

Do not edit files, install tools, execute project code, commit or publish in this
proposal. Wait for approval of bounded guidance changes before applying them.
The intended target output is adapted contributor guidance, concise native agent
instructions and a compact adoption ledger—not the full kit in always-on context.
```

The reusable prompt deliberately has **no hard-coded release number**. It resolves
the supplied manifest's declared release at invocation, then pins the exact
verified source for reproducibility and later three-way updates. The supplied kit
may itself be older; this is not a claim to find a global "latest" release. A
changed manifest/package during the session is a conflict requiring review, not
permission to silently adopt different rules. A maintainer can explicitly select
an older approved release when needed.

### When the kit folder is inaccessible

The agent can only read locations allowed by its actual client/environment. A
local folder available to an IDE may be unavailable to a CLI sandbox or cloud
agent. Pasting text loses its source location; copying only the bootstrap into a
target makes its sibling references point to missing target files. Neither action
lets the agent infer a private source path. Explicitly attach/paste readable
resources and their source context instead of asking it to search unrelated files.

| Task | Resources to supply explicitly when folder access is unavailable |
| --- | --- |
| Ordinary untracked proposal | Whole bootstrap; no verified release/adoption claim |
| Tracked deployment | Bootstrap, manifest, versioning workflow, release index/integrity pins and corresponding preserved source package in a form the client can safely inspect/verify |
| Selective update | Tracked-deployment resources plus previous source baselines referenced by the target ledger |
| Optional adherence audit/planning | Remediation companion and approved target rules; opt in separately |

If package inspection or digest verification is unsupported, report that limit;
do not replace verification with an agent's assurance. An untracked bootstrap
proposal remains possible, but it is not the tracked deployment above. No
automatic archive extraction into the target, tool installation or external
service access is implied. Loading the remediation companion alone does not opt
into it; its default remains off.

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

This does **not** mean omitting rules from everyday development. Keep essential
scope, test-integrity, safety, validation/reporting and documentation-ownership
decisions actionable in the generated native instructions; read canonical detail
when relevant. Keep release ledgers, archives and setup/remediation procedures
outside routine automatic context. The target guidance remains in effect after
deployment; the setup prompt need not run again for every code change.

## Version tracking and selective updates

The public name and folder name are **AI Guidance Toolkit**; the current source
identifier is `ai-guidance-toolkit`. **1.0.0 was the first production release**,
containing the finalized rules and workflows as one initial baseline. All eighteen
rule revisions, all four component revisions and the metadata schema started at 1.
Subsequent changes follow the versioning process below; the live manifest owns
the current release and revisions.

Production is the maintainer's release designation, not evidence of target
adoption, client loading or application adherence; this repository does not
record target deployments. Every deployment still requires repository-specific
review, approved decisions and the applicable validation.

The [release manifest](release.json) is the single owner of the kit release,
per-rule revisions and workflow/component revisions. The
[versioning workflow](versioning.md) owns release maintenance, the compact target
ledger format, three-way reconciliation and release history. Frozen
release directories preserve source archives and an integrity inventory; they
are historical comparison evidence, not competing live rulebooks.

For the first deployment, use a verified preserved release, adapt applicable rules
and record authorized decisions in a small ledger section at an existing owner.
Do not mark rules adopted merely because the toolkit or target guidance exists.

For a later update, invoke the same bootstrap with `SOURCE_RELEASE` pinned to the
requested release and begin in propose mode. Explicitly load its manifest and
versioning workflow, plus previous source snapshots used by the target ledger.
The agent compares previous source, new source and actual local guidance, proposes
only relevant owner/summary changes and preserves local variations. Approve the
bounded guidance changes before apply; adoption metadata advances only for actual
reconciled decisions. No updater, recurring automation or new application gate is
installed. Existing metadata alone never supplies approval.

Partial adoption is supported: "checked against release X" is different from
"all applicable changes adopted." Missing baselines, changed local content,
deferred revisions and integrity limits are explicit, not silently overwritten.
An editorial or workflow-only release does not require rewriting every rule.
Matching versions do not prove application adherence or authorize remediation.
Ordinary untracked proposals remain possible when release resources are missing;
do not present them as a verified deployment.

## Optional adherence audit and remediation planning

After rules are approved, opt into the
[adherence and remediation workflow](remediation.md). Its distinct purpose is to
assess existing code/process evidence and plan strategic improvements—not to
define another rulebook or automatically modernize the application.

| Selection | Result | Authority |
| --- | --- | --- |
| `REMEDIATION=off` | Existing guidance-setup behavior; default | No adherence audit or application remediation |
| `REMEDIATION=audit` | Per-rule/clause assessment, inspection scope, evidence, gaps/unknowns and candidate responses | Read-only; no project-code/test execution or file edits |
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
unless an artifact is separately requested. These are agent instructions, not
deterministic enforcement or a new tool/gate.

## Mode and remediation combinations

A quick reference for choosing settings. It summarizes the
[bootstrap inputs](bootstrap.md#optional-inputs) and the
[remediation invocation](remediation.md#invocation-and-authority), which remain
the authoritative definitions. Two independent settings apply:

| Setting | Options | Default | Controls |
| --- | --- | --- | --- |
| `MODE` | audit, propose, apply | propose | Guidance files. Only apply writes, and only guidance/documentation |
| `REMEDIATION` | off, audit, plan | off from the bootstrap; audit when remediation is run directly | Assessment of existing code against **approved** rules. Always read-only |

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
| 3 | audit | plan | As 2, plus ranked remediation batches | Full read-only review of an already-governed repository |
| 4 | propose | off | Report and design guidance changes; no edits | Normal first step (both defaults) |
| 5 | propose | audit | Propose changes; assess code against existing approved rules; proposals stay pending | Revise rules while seeing current adherence |
| 6 | propose | plan | As 5, plus ranked remediation batches | As 5, with a plan |
| 7 | apply | off | Write approved guidance only (and, for verified tracked adoption, the ledger) | Normal second step after approving 4 |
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

For bootstrap runs, start from the [sample deployment prompt](#sample-deployment-prompt)
and change only its `MODE` and `REMEDIATION` lines. The fragments below are
shorthand for those lines, not replacements for the source-verification steps.

| # | Setting lines or request |
| --- | --- |
| 1 | `MODE=audit` and `REMEDIATION=off` |
| 4 | `MODE=propose` and `REMEDIATION=off` (the sample as written) |
| 7 | After reviewing 4 in the same conversation: "Approved, apply the proposal." |
| 9 | `MODE=apply` and `REMEDIATION=plan` |
| 10 | "Run the AI Guidance Toolkit remediation workflow on \<TARGET_REPOSITORY_ROOT\> using its approved rules." |
| 11 | As 10, adding `REMEDIATION=plan` |

Make [remediation.md](remediation.md) accessible or attach it for 2, 3, 5, 6, 8,
9, 10 and 11; a link alone does not load it.

### Common paths

- **New repository, step by step:** 4 → approve → 7 → 10 or 11.
- **New repository, one run:** 9.
- **Existing approved rules, code check only:** 10 or 11.
- **New toolkit release:** 4 with the requested `SOURCE_RELEASE` → approve → 7,
  following the [versioning workflow](versioning.md#reconciliation-procedure);
  optionally 10 afterwards.

## Deployment options, ranked

Ranking favors portability, low maintenance and evidence-based adaptation for
existing Python projects. It is not a claim that one method fits every team.

| Rank | Option | Advantages | Trade-offs / best fit |
| --- | --- | --- | --- |
| **1 — delivered** | One neutral bootstrap, pasted or explicitly attached | Works with any capable approved coding agent; self-contained; no installation/dependencies; inspects rather than imposing a layout | Requires an invocation and review for each repository; agent execution is nondeterministic; audit consumes context. Best default across different repositories/clients. |
| **2** | Thin personal prompt/command launcher pointing to this bootstrap | Convenient repeat invocation; one maintained workflow; no runtime dependency | Registration, arguments and file-access rules differ by client; launcher must explicitly load the source, not merely link it. Best if one client is used repeatedly. |
| **3** | On-demand skill bundle with shared rule catalog and staged resources | Strong fit for repeated multi-phase onboarding and larger maintained assets; can separate discovery, implementation and verification | Skill discovery/schema/support vary; resources can fail to load; packaging, trust review and installation add maintenance. Best when reuse volume justifies a maintained bundle. |
| **4** | Versioned template repository or generator | Reviewable releases; consistent fleet distribution; deterministic structure checks are possible | Static scaffolds do not infer correct local policy; generated copies drift; a generator adds code, updates and tests. Best for an organization intentionally funding central maintenance. |
| **5** | Manually copy a checklist/document skeleton | Easy to inspect; works offline without an agent; no integration required | Most manual work, omissions and stale copies; weak repository discovery unless the maintainer performs it. Best where automation or file-editing agents are unavailable. |

Only option 1, with passive release tracking and source snapshots, is created here.
No personal launcher, skill, hook, generator,
repository entry point or editor/global setting has been installed or changed.
Those are deployment alternatives, not prerequisites or hidden next steps.

If choosing option 2 later, use the client's supported user-level prompt/command
location. A thin launcher should explicitly read the maintained bootstrap and
forward user inputs, leaving the full workflow in one owner. For VS Code prompt
files, native registration uses a prompt file in a supported prompt location;
putting this Markdown in an arbitrary personal folder does **not** register a
slash command. Avoid hard-coding a model, private absolute path or global policy
into a team-shared launcher. Verify support before installing anything.

## What should be generated in a target repository?

Usually the smallest useful result is:

- An existing contributor guide or appropriately justified section/file owning
  detailed authoring rules.
- A short native instruction entry point, or one shared entry point with only
  necessary client adapters.
- A direct link from existing contributor/overview navigation.
- Optional scoped Python guidance if it materially reduces always-on context.
- For verified tracked adoption, a compact ledger section at an existing owner,
  linking actual local rules and their source baselines—not another rulebook.

These are responsibilities, **not fixed application-specific paths**. A small
project may need only two existing files updated. Existing setup/validation
procedures, command examples and configuration remain with their current owners.
The discovery report and rule-coverage table normally stay in the conversation.

### Agent selection, not model selection

Standard agent filenames below are interoperability identifiers, not examples
borrowed from another Python project. Select only what the actual client needs.

| Client situation | Recommended decision |
| --- | --- |
| Multiple compatible agents | Prefer shared AGENTS.md essentials plus canonical detail at an existing documentation owner. Add a thin native adapter only where necessary and verified. |
| Copilot | Verify support for the exact IDE/CLI/cloud/review feature. Choose AGENTS.md or .github/copilot-instructions.md as primary, not two complete rulebooks. Optional .github/instructions/\<topic\>.instructions.md uses `applyTo` and a meaningful description. |
| Claude Code | Verify version, settings and ancestor/local CLAUDE files. Current native AGENTS.md support is conditional, not universal. A supported CLAUDE.md `@AGENTS.md` import can bridge incompatible configurations without a body copy. Optional .claude/rules/\<topic\>.md uses `paths`, not `applyTo`. |
| Codex | Use the applicable AGENTS.md chain. Working directory, existing overrides and context budget matter; editing a nested file does not itself guarantee nested guidance loaded. |
| Other or unknown clients | Verify their native mechanism. If unavailable, explicitly attach/read shared guidance and report manual activation rather than claiming auto-discovery. |

Native imports and Markdown links are different. An import can load content where
the client supports it; a link alone does not guarantee inclusion. Imports still
consume context. Do not solve discoverability by importing every document or
maintaining full copies for each agent. Avoid changing personal or managed
settings as a side effect of repository setup.

### Verification and evidence limits

Check separately:

1. **Static correctness:** content, ownership, links/anchors, frontmatter, scopes,
   placeholders, preservation of existing rules and absence of unintended edits.
2. **Discovery and inclusion:** the intended client actually finds/includes the
   applicable entry points and reads needed supporting documents.
3. **Observed behavior:** a fresh-session representative task follows the rules
   without the user restating them. Use safe read-only tasks in relevant launch
   directories/scopes; this is guidance-delivery verification, not authorization
   for project-code execution or a runtime check during remediation audit/plan.

None proves universal compliance. Syntax/link validation cannot substitute for
client checks; an agent saying it loaded a file is not independent proof. Guidance
does not enforce behavior or replace human review, permissions or existing CI.
Do not transmit code to unapproved agents or trigger real side effects to test
these documents. Report every unavailable check honestly.

## Rule coverage and adaptation

The [bootstrap's rule catalog](bootstrap.md#rule-catalog--adapt-do-not-paste-wholesale)
is the single portable rule inventory. This table is navigation, not a second
policy definition. Each execution must explain every rule group's disposition.

| Groups | Coverage |
| --- | --- |
| [R01](bootstrap.md#r01--evidence-and-existing-conventions)–[R04](bootstrap.md#r04--architecture-ownership-and-public-contracts) | Evidence, proactive reuse, proportionate task-supporting refactoring within scope, approval before scope expansion, purposeful design, ownership, contracts, deliberate contract changes and contract docstrings |
| [R05](bootstrap.md#r05--explicit-error-handling)–[R08](bootstrap.md#r08--compatibility-packaging-and-dependencies) | Python errors and single-boundary failure reporting, boundary validation, resources and trust-boundary security, verified typing, compatibility, packaging, dependencies and new-dependency vetting |
| [R09](bootstrap.md#r09--meaningful-tests-of-behavior)–[R11](bootstrap.md#r11--existing-validation-and-honest-evidence) | Observable outcomes, deterministic and isolated tests, contract-relevant negative checks, proportionate unit-level or suitable alternative coverage, characterization tests before refactoring untested behavior, failing-test and stored-output integrity, no unjustified check suppressions, evidence-based failure attribution and actual validation evidence |
| [R12](bootstrap.md#r12--secrets-artifacts-and-execution-safety)–[R13](bootstrap.md#r13--external-references-and-supply-chain-boundaries) | Secrets, local files/artifacts, side effects, read-only reference research versus separately approved package acquisition/workflow activation, external-content trust and provenance |
| [R14](bootstrap.md#r14--one-authoritative-documentation-owner-per-topic)–[R16](bootstrap.md#r16--effective-agent-aware-instruction-delivery) | Documentation ownership/purpose/lifecycle/prose, inline essentials and client-aware delivery |
| [R17](bootstrap.md#r17--organization-policy-and-human-accountability)–[R18](bootstrap.md#r18--review-local-work-preservation-and-handoff) | Actual organizational policy, human responsibility, diff review including leftover debugging code, local work and honest handoff |
| [R19](bootstrap.md#r19--diagnostic-logging) | Diagnostic logging: useful safe context, standard severity levels, no noise or secrets, existing logger ownership and Python logger defaults |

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
2026-11-06. Recheck the target's actual version/settings at deployment; current
web documentation may describe features unavailable in an installed client.

- [VS Code instruction formats, harnesses and inclusion](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- [GitHub feature-by-feature instruction support](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Copilot CLI discovery, imports and session refresh](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- [Claude Code memory, native imports and AGENTS.md conditions](https://code.claude.com/docs/en/memory)
- [Codex instruction discovery and working-directory chain](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
