# Maintainer decisions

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
    cases](../tests/README.md) show. Compare each complete rule with its source.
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
