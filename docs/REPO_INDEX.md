# Repository index

This index lists what each folder holds. The [README](../README.md) introduces the toolkit and links to its guides. The README doesn't link here yet: see the [temporary exception](../.agent-rules/layout.md#current-paths).

| Group | Directory | Contents |
|---|---|---|
| Start here | [`./`](../) | README, agent entry point and licence |
| Released skill | [`skills/ai-guidance-toolkit/`](../skills/ai-guidance-toolkit/) | The skill people install: rule catalog, deployment, assessment and versioning guides, changelog and release manifest |
| Released skill | [`skills/ai-guidance-toolkit/agents/`](../skills/ai-guidance-toolkit/agents/) | Codex settings for the skill |
| Released skill | [`skills/ai-guidance-toolkit/scripts/`](../skills/ai-guidance-toolkit/scripts/) | Helper that checks a list of paths during a layout review |
| Release checks | [`.githooks/`](../.githooks/) | Git hooks and scripts that prepare and check a release, with their tests |
| Testing | [`tests/`](../tests/) | Manual cases for what the toolkit tells agents to do |
| Testing | [`tests/guidance/`](../tests/guidance/) | Checks of which guidance agents open, and the test of this index |
| Testing | [`tests/guidance/profiles/`](../tests/guidance/profiles/) | What those checks expect in each repository that uses the toolkit |
| Guides | [`docs/`](./) | This index |
| Guides | [`.agent-rules/`](../.agent-rules/) | Rules for working on this repository that `AGENTS.md` tells agents to read, by topic |
| Guides | [`.agent-rules/ai-guidance/`](../.agent-rules/ai-guidance/) | How to change those rules, with this repository's own lock file and ledger |

Two files in the skill folder are generated, so don't edit them by hand. [`write-release-files`](../.githooks/write-release-files) makes `rule-history.md` from the rule text and the release tags, and `CHECKSUMS` from the other files in that folder.
