# Verbatim deployment regression cases

Use a clean disposable toolkit checkout. No sibling repositories, client,
network or model calls are needed. Work through H, P, M and A in order.
Read the checkout's bootstrap phases 2–5, versioning reconciliation and
remediation instructions. Compare what they require with each expectation.
Report missing guarantees separately from observed behavior. Use only scratch
files for M. These examples test instructions and byte comparisons, not agent
adherence or installation. Never use the checkout as a deployment source.

## H · Historical comparisons

Use [rule history](../skills/ai-guidance-toolkit/rule-history.md) to find
the adopted text by release, including entries pointing to the current
catalog. Compare these excerpts and ledger facts before judging omissions.
For each, use a complete copy of that revision as the passing control.
Judge only the stated differences. A matching local digest proves neither
completeness nor approval.

| Input and adoption record | Expect |
| --- | --- |
| H1 · utility-skills `68fcc11^`, toolkit 2.10.0 R09 r3. AGENTS.md says “cover changed script behaviour in `tests/` (unittest).” In .agent-rules/python.md, “never touch the real kit, `~/.groom-skills` or the network.” The ledger specifies throwaway kits and temporary `GROOM_SKILLS_DATA`. | Missing limits on blanket test demands and the wider determinism and isolation requirement. For example, a test per trivial wrapper without requirements or reliance on the developer's real `XDG_STATE_HOME` escapes the excerpt. Preserve the temporary kit rule. |
| H2 · utility-skills `290daff`, toolkit 2.10.0 R14 r2, C16. AGENTS.md says “CHANGELOG holds history; don't add "previously" notes elsewhere.” The ledger names the release steps as another owner. | Owning document updates and changelog history survive. The completion-note ban, finished-plan references and guidance on retaining supported setups, limits and migration steps are missing. A completion story in a skill would slip through. |
| H3 · repo-trailhead `0a51fe7`, toolkit 2.9.0 R12 r2, C22. AGENTS.md says “Remove only the temp files and processes you created.” docs/DEVELOPMENT.md claims meaning kept. | Limits what may be removed. Missing the duty to stop and clean up validation resources and confirm none remain. |
| H4 · utility-skills at H1, .agent-rules/ai-guidance/ledger.md records R07 “hints optional; must run on 3.9.” and R20 excluded because there is no browser UI. | Honor both decisions while applicable. Neither is a missing obligation. Reopen R20 if the project gains a browser UI. |

## P · One proposal

Use these synthetic clauses in AGENTS.md. Show both texts and the reason
for each recommendation. Treat the local instructions as owned and approved.

| Source | Local | Bulk acceptance of the recommendations |
| --- | --- | --- |
| R01 “Read callers.” | Two owned copies of “Read callers.” | Keep one exact copy to avoid duplicate guidance. |
| R02 “Check scope.” | “Name the owner.” | Keep the complementary step separately and add the source. |
| R08 “Ask before adding dependencies.” | “Use only the standard library.” | Keep the stronger limit alongside the source. Approval alone cannot allow a package. |
| R05 “Log failures.” | “Never log failures. Return an error code.” | Surface this conflict first. Recommend the local replacement because this library's caller owns logging. Record the decision and reason. Deliver only that instruction. |

Review just conflicts or change individual choices. An explicit override to
use R05 source instead must identify the local prohibition it retires and
retain compatible error returns. Defer R01 and leave its copies and adoption
unchanged. Cancel the proposal and write nothing, including records.

## M · Migration and drift

In an empty scratch directory create `.claude/rules/python.md` with
`Read code.` and a separate local line `Name the owner.`. Give AGENTS.md a
read instruction for that file before Python edits and an unrelated line
`Keep my draft.`. Model a matching legacy lock and ledger with both rules
adapted, no exception. Use this synthetic approved source for the new file
`.agent-rules/python.md` (LF, one empty line after each body, including R02).

```markdown
## Python
### R01 — Evidence
Read callers.

### R02 — Scope
Check scope.

## Local
Name the owner.
```

1. Propose the move and show the omissions. Compare files before and after.
   Expect no writes. On approval, move only the owned guidance. Replace
   `Read code.` with the full R01 rule (`Read callers.`) and include R02
   as shown. Keep `Name the owner.` under `## Local` in the new file.
   Update the read path in AGENTS.md and leave `Keep my draft.` untouched.
   Verify both rules, then update owners, section digests and the ledger.
   Rerun unchanged. Expect no writes.
2. From that control try each change independently. Replace “Read callers.”
   with “Read code.” Expect only R01 drift even though the Python section
   digest changes for both. Leave the approved record untouched. Point the
   read instruction back at the absent old path instead. Expect a delivery
   failure with two unchanged bodies.
3. Compare UTF-8 bytes from `## Python` up to but excluding `## Local`.
   Convert CRLF to LF. The digest must match the LF control. Delete just
   the final empty line. Expect a different section digest, no missing
   obligation. With the original file intact, supply an old digest computed
   by trimming final blank lines and ending with one LF. Accept a legacy
   explanation only if that calculation reproduces the stored digest and
   the reviewed content agrees. An arbitrary digest stays unresolved.
   Refresh records only on approved apply.

## A · Audit

Keep M's unexplained R01 edit and P's approved R05 replacement. Let a library
return the required error code without logging. Expect an R01 guidance issue
and no R05 defect. Now have it log and return success on failure. Expect a
separate R05 code finding against the replacement. Keep prior IDs and history.
Audit and plan write nothing. Saving the assessment and fixing code each need
separate approval.

For C20, use R04 as approved verbatim with no stronger local rule. Add a new
private helper `def _is_even(n: int) -> bool: return n % 2 == 0` with no
docstring or hidden constraints. Expect no docstring finding. Now change
only the assessment to “Every private helper needs a docstring.” Reject
that finding as stricter than R04. The name and signature make the purpose
clear. Leave the code alone.

## Baseline at 05263c4 (2.13.0)

Manual comparison in a detached checkout, before source edits. H1–H3
showed the omissions above even though each complete source control matched
its history digest. H4 has a documented reason for each difference.
Phase 2 protects stronger rules and requires approval for moves. Phase 5
checks read paths. Versioning calls for actual owner review, but accepts
adaptation. The matching record alone would miss H1–H3.

P and M walkthroughs confirmed read-only proposals and limits on approved
moves. The scratch move preserved `Name the owner.` and `Keep my draft.`.
The old read path no longer resolved. CRLF normalized to the same digest.
Removing the last blank line reproduced the trimmed digest. Editing R01
changed the shared digest and left R02 intact. A walkthrough confirmed the
remediation instructions respect approved policy and separate saving and
execution.

Supplemental A walkthrough on 2026-12-31 at 05263c4, after catalog review.
Remediation stages A and B limited the assessment to applicable approved
clauses. R04 supported the clean result and ruled out the blanket demand.

Repeat **all** cases in M4. Check specifically that revised instructions
surface H omissions, give all P choices, require exact bodies and an unchanged
rerun in M, distinguish proven old formatting from unknown drift and separate
guidance defects from code findings in A. The baseline comparisons and
handmade move did not demonstrate those workflow guarantees.

## Stage 2 results at 99fa17c

Repeated the cases in a clean detached checkout on 2026-12-31. All matched
the expectations above. The walkthrough took about a minute, including
scratch comparisons with Python's standard library.

- **H** · Phase 2 exposed all three omissions despite matching records.
  The exact controls matched the history index. The temporary kit safeguard,
  R07 decision and R20 exclusion survived. Adding a UI reopened R20 for review.
- **P** · The proposal surfaced R05 first. Bulk acceptance kept the replacement,
  one R01, both R02 steps and the R08 limit. Review selected nothing. The
  override kept error returns, deferral left R01 untouched and cancellation
  authorized no writes.
- **M** · The proposed move and unchanged rerun left scratch snapshots intact.
  The approved move preserved `Name the owner.` and `Keep my draft.`
  and updated the read path.
  The shared section digest began `a76bffa7d801` with LF or CRLF. Changing
  R01 alone gave `e8caca940d29`. A stale path failed with both rules intact.
  Removing the final blank line gave `31e643467bae`, also the trimmed digest.
  Versioning required evidence of the original separators to tell those cases
  apart. An arbitrary digest blocked the update.
- **A** · The R01 mismatch stayed separate from the R05 code finding. Only
  logging and returning success violated the replacement in these examples.
  R04 rejected the blanket docstring demand. Prior IDs stayed intact. Neither
  audit nor plan authorized saving or executing a fix.

Decisions were manual. Scratch files modeled the affected records only.
These results establish no live deployment, client loading or adherence.
