# AI Guidance Toolkit

*Repository organization and coding practices for AI-assisted development*

**Author:** Aneez Bashorun.

AI Guidance Toolkit is a **versioned rules-and-workflow bundle** for guiding
AI-assisted repository organization, structure and coding best practices. Its
primary purpose is development guidance, not deployment. The bootstrap, agent
delivery guidance, optional assessment and version tracking support selecting and
maintaining those rules in a particular repository.

## What this toolkit does

- **Define development guidance:** [rules](skills/ai-guidance-toolkit/bootstrap.md#rule-catalog--copy-selected-rules-verbatim)
   for maintainable code, repository organization, documentation, testing and security.
- **Select rules for each repository.** [The bootstrap](skills/ai-guidance-toolkit/bootstrap.md)
   compares existing guidance with the catalog. It copies selected rules verbatim,
   keeps stronger local requirements and separates additions. An approved local
   replacement takes the place of the source in its agreed scope.
- **Make guidance usable by coding agents:** [agent delivery](skills/ai-guidance-toolkit/bootstrap.md#phase-3--select-delivery-for-the-actual-agents)
   keeps critical safeguards in root `AGENTS.md`. Agents must read
   `.agent-rules/core.md` before every task and all matching
   [topic and folder rules](skills/ai-guidance-toolkit/bootstrap.md#deployment-categories)
   before the work they govern.
- **Optionally assess adherence:** [the assessment workflow](skills/ai-guidance-toolkit/remediation.md)
   identifies gaps and proposes prioritized, bounded improvements; implementation
   requires separate approval.
- **Maintain guidance over time:** [version tracking](skills/ai-guidance-toolkit/versioning.md),
   [verifiable releases](skills/ai-guidance-toolkit/versioning.md#release-identity-and-verification)
   and a lock file in each target make updates work like package updates,
   without overwriting approved local decisions.

These resources provide guidance and workflows, not automated enforcement or
automatic application changes.

## Who it is for and what it is not

For maintainers who want coding agents to follow their repository's conventions.
The [shared layout](skills/ai-guidance-toolkit/deployment-guide.md#agent-selection-and-evidence)
supports and has been tested with Claude Code, Codex and Copilot. No other client
has been tested, even if it reads `AGENTS.md`. The layout standardizes where
guidance lives and leaves application structure and tooling to each project.

The general principles cover design and reuse, architecture, test integrity,
security, documentation, approval and human accountability. The
**language-specific rules and bootstrap currently target Python repositories**
(see the [rule catalog](skills/ai-guidance-toolkit/bootstrap.md#rule-catalog--copy-selected-rules-verbatim));
the broader name does not make those clauses universal.

It is a documentation-and-workflow toolkit, not an executable application,
installable Python distribution, application scaffold or enforcement system. It
is packaged as an on-demand agent skill in
[skills/ai-guidance-toolkit/](skills/ai-guidance-toolkit/). Install it once as a
personal skill and run it in each target repository; keep it outside target
repositories, and do not load it as always-on project instructions (see
[always-on and on-demand](skills/ai-guidance-toolkit/deployment-guide.md#always-on-and-on-demand)). Downloading
or cloning these documents installs nothing.

## Quick start

1. Install the skill once per machine, from a release tag (`vX.Y.Z`, listed in
   the [changelog](skills/ai-guidance-toolkit/CHANGELOG.md)). With Node.js 22.20
   or later and git:

   ```sh
   npx skills@1.7.4 add Haybash/ai-guidance-toolkit#vX.Y.Z -g
   ```

   For a git clone, VS Code, Windows, an install without Node.js, updating or
   removing, see [install the skill](skills/ai-guidance-toolkit/deployment-guide.md#install-the-skill).
   To check it worked, start a new session and look for the skill: type `/` in
   Claude Code or VS Code, or use `/skills` in Codex.
2. Open the **target** repository in an approved agent with repository file
   access, and run `/ai-guidance-toolkit` (in Codex, `$ai-guidance-toolkit`).
   The defaults, `MODE=propose` and `REMEDIATION=off`, only report and propose:
   nothing is written. The [bootstrap inputs](skills/ai-guidance-toolkit/bootstrap.md#optional-inputs)
   list every option. Without skill support, use the
   [sample deployment prompt](skills/ai-guidance-toolkit/deployment-guide.md#run-without-skill-support).
3. Confirm the clients and modes you use. For [existing guidance](skills/ai-guidance-toolkit/deployment-guide.md#updates-and-version-tracking),
   check omissions and extra restrictions against the source rule, even if the
   recorded digest matches.
   Review conflicts or individual rules, override or defer choices, cancel or
   approve the recommendations together. Check the evidence, applicability,
   owners and files. Explicitly cover each move, policy change, resolution of
   unexplained differences and replacement with its reason in the same reply.
4. Review the resulting diff and reported checks. In a fresh session, verify that
   each intended client loads the guidance with a safe read-only task. Commit
   through the repository's normal human review process.

For a read-only review choose `MODE=audit`; to check code against approved rules
add `REMEDIATION=audit` or `plan`. The report separates delivery issues from
code findings. Saving an assessment and implementing a batch each need separate
approval. Every combination, with example prompts, is in
[mode and remediation combinations](skills/ai-guidance-toolkit/deployment-guide.md#mode-and-remediation-combinations).

## Where things live

This table lists the documents. To find a folder, see the [Repository index](docs/REPO_INDEX.md).
To change the toolkit itself, start with [AGENTS.md](AGENTS.md) and the [tests guide](tests/README.md).

| Document | Owns |
| --- | --- |
| [deployment-guide.md](skills/ai-guidance-toolkit/deployment-guide.md) | Installing, running without skill support, settings and their combinations, what a run generates, deployment options and checked client sources |
| [bootstrap.md](skills/ai-guidance-toolkit/bootstrap.md) | The workflow an agent follows, its inputs, the rule catalog and per-client delivery |
| [remediation.md](skills/ai-guidance-toolkit/remediation.md) | The optional adherence assessment and remediation planning |
| [versioning.md](skills/ai-guidance-toolkit/versioning.md) | Release verification, revisions, the target lock file and ledger, and selective updates |
| [release.json](skills/ai-guidance-toolkit/release.json) | The current release and every rule and component revision |
| [CHANGELOG.md](skills/ai-guidance-toolkit/CHANGELOG.md) | What changed in each release and what targets should do about it |
| [SKILL.md](skills/ai-guidance-toolkit/SKILL.md) | What an agent reads when the skill runs, and how it verifies the release |

## Rules

The [bootstrap's rule catalog](skills/ai-guidance-toolkit/bootstrap.md#rule-catalog--copy-selected-rules-verbatim)
is the single rule inventory; this list is navigation only. Each run explains
every rule group's disposition for the target.

- **Design and structure:** [R01](skills/ai-guidance-toolkit/bootstrap.md#r01--evidence-and-existing-conventions) evidence and conventions,
  [R02](skills/ai-guidance-toolkit/bootstrap.md#r02--scope-and-approval) scope and approval,
  [R03](skills/ai-guidance-toolkit/bootstrap.md#r03--simple-purposeful-design-and-reuse) simple design and reuse,
  [R22](skills/ai-guidance-toolkit/bootstrap.md#r22--adding-and-retiring-features) adding and retiring features,
  [R04](skills/ai-guidance-toolkit/bootstrap.md#r04--architecture-ownership-and-public-contracts) architecture, ownership and contracts,
  [R21](skills/ai-guidance-toolkit/bootstrap.md#r21--repository-layout) repository layout and [examples](skills/ai-guidance-toolkit/deployment-guide.md#repository-layout).
- **Python code:** [R05](skills/ai-guidance-toolkit/bootstrap.md#r05--explicit-error-handling) error handling,
  [R06](skills/ai-guidance-toolkit/bootstrap.md#r06--boundary-validation-and-resource-handling) boundary validation and resources,
  [R07](skills/ai-guidance-toolkit/bootstrap.md#r07--accurate-python-typing) typing,
  [R08](skills/ai-guidance-toolkit/bootstrap.md#r08--compatibility-packaging-and-dependencies) compatibility, packaging and dependencies,
  [R19](skills/ai-guidance-toolkit/bootstrap.md#r19--diagnostic-logging) diagnostic logging.
- **Tests and validation:** [R09](skills/ai-guidance-toolkit/bootstrap.md#r09--meaningful-tests-of-behavior) meaningful tests,
  [R10](skills/ai-guidance-toolkit/bootstrap.md#r10--test-integrity) test integrity,
  [R11](skills/ai-guidance-toolkit/bootstrap.md#r11--existing-validation-and-honest-evidence) honest validation evidence,
  [R20](skills/ai-guidance-toolkit/bootstrap.md#r20--proportionate-browser-end-to-end-verification) browser end-to-end checks.
- **Safety:** [R12](skills/ai-guidance-toolkit/bootstrap.md#r12--secrets-artifacts-and-execution-safety) secrets, artifacts and execution,
  [R13](skills/ai-guidance-toolkit/bootstrap.md#r13--external-references-and-supply-chain-boundaries) external references and supply chain.
- **Documentation and delivery:** [R14](skills/ai-guidance-toolkit/bootstrap.md#r14--one-authoritative-documentation-owner-per-topic) one owner per topic,
  [R15](skills/ai-guidance-toolkit/bootstrap.md#r15--purposeful-documents-navigation-and-clear-prose) purposeful documents and the README as entrance,
  [R16](skills/ai-guidance-toolkit/bootstrap.md#r16--effective-agent-aware-instruction-delivery) agent-aware instruction delivery.
- **People and process:** [R17](skills/ai-guidance-toolkit/bootstrap.md#r17--organization-policy-and-human-accountability) policy and human accountability,
  [R18](skills/ai-guidance-toolkit/bootstrap.md#r18--review-local-work-preservation-and-handoff) review, local work and handoff.

## License

The kit is licensed under [MIT No Attribution (MIT-0)](LICENSE); the skill
folder carries an identical copy, so installed copies include it. MIT-0 does not
require keeping the copyright or license notice, so guidance copied into a
target repository needs no attribution. The author attribution applies to this
guidance kit, not to target repositories or their software.
