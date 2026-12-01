# Continuity between audits

Apply [the contract](AUDIT-CONTRACT.md). Use this for both project and creative reviews. Store project facts in that project's `artifacts/audit/`, never in the reusable kit or another project's memory.

## Start with what is already known

Read the project's current state, decision log and evidence register if they exist. Confirm the project, target revision, artifact date, audience, milestone and current instructions. A past report is a historical observation, not proof of today's state. If no records exist, create only the compact records needed for this review; their absence is not a defect or a reason to stop supported work.

Use three stable files relative to the target project:

| File | Template | Purpose |
|---|---|---|
| `artifacts/audit/current-state.md` | [Audit state](../templates/AUDIT-STATE-TEMPLATE.md) | Current scope, progress, active findings and next action |
| `artifacts/audit/decisions.md` | [Decision log](../templates/DECISION-LOG-TEMPLATE.md) | Explicit choices, preferences, rejected alternatives and revisit conditions |
| `artifacts/audit/evidence.md` | [Evidence register](../templates/EVIDENCE-REGISTER-TEMPLATE.md) | Source records, observations, freshness and dependent findings |

These are proposed default paths, not instructions to overwrite unrelated files. Reuse established equivalent records and record their location. Keep one current-state file for the scoped project; dated final reports remain history. Link existing screenshots, logs and recordings instead of recopying them for every run. Do not automatically delete evidence or run file-retention jobs. No database, background process, Obsidian, external sync or agent-specific memory service is required.

## Decisions that stay decided

Record explicit user/owner decisions immediately with their source, scope and rationale if supplied. Do not invent rationale, approval or risk acceptance. Proposed changes remain PROPOSED; explicit settled choices are ACTIVE; replaced choices become SUPERSEDED with a pointer; withdrawn choices become WITHDRAWN. An old decision remains historical evidence even when no longer active.

Do not reopen an active choice merely because a different assistant, personality or aesthetic preference disagrees. Identify the specific new evidence, changed requirement, changed scope, contradiction or recorded revisit trigger that warrants review. A current material defect is still reportable; cite the new observation and affected decision instead of silently treating the old choice as void. Decisions do not convert a defect into a pass or authorize unrelated actions.

Keep explicit preferences until superseded, withdrawn or outside their declared scope. Inactivity is not revocation. An observed pattern is a CANDIDATE preference, not an instruction. Repetition by assistants, repeated imports of one statement, and an agent's own compliance are not independent confirmation. Apply clear user instructions without asking them to approve the same choice again. A conflict between explicit instructions is resolved by current intent and scope; ask only when the unresolved choice materially blocks the work.

## Resume by checking changes

Compare the current target with the last reviewed revision. Identify changed components, dependencies, content, rules and requirements. Reuse historical evidence only when its scope still matches and relevant dependencies remain unchanged, with a recorded reason. Otherwise mark it stale or unverified and choose the smallest check that addresses the uncertainty. A newer timestamp alone does not establish truth.

Carry stable IDs across runs: D-001 for decisions, E-001 for evidence, F-001 for findings, prefixed by the project identifier when combining projects. Do not recycle IDs. One cause keeps one finding ID even when several personalities discuss it. Finding lifecycle: OPEN / FIX PROPOSED / FIXED-VERIFIED / REOPENED / WITHDRAWN. A report of a fix is not verification. Reopen a verified fix only with new evidence or changed applicability, recording why. Unverified present applicability remains an evidence gap, not an invented recurrence.

## Close or hand off

Update current state after a meaningful phase, interruption or final report, not every tool call. Include exact completed scope, evidence, pending work, failed approaches, decisions to preserve and one concrete next action. Separate attempted, completed and not-run checks. Preserve unknowns and limitations rather than compressing them into success.

Record any conflicting concurrent edits before updating shared records; do not overwrite another review's progress. State the author/reviewer and timestamp. Another assistant reads these files and checks the current artifact; it does not inherit imagined access, permissions, hidden transcripts or independent-human validation. No automated memory promotion or nightly task is created by this protocol.
