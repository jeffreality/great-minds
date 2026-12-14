# Run a project audit

## Entry and scope

Read [the contract](core/AUDIT-CONTRACT.md), [manifest](core/AUDIT-MANIFEST.md), applicable repository instructions and the project brief if present. Start with the priorities in the request or brief. If the brief is blank, use the available evidence and flag any assumptions.

Establish the target, milestone, revision/date, users, purpose, constraints, and decision to inform. Record available source, rendered artifacts, runtime, browser, external research and participant evidence. Screen every manifest method and record APPLIES / N/A / UNKNOWN with reasons.

Read [audit continuity](core/AUDIT-CONTINUITY.md). Load existing project audit state, decisions and evidence if present; reconcile the current target and changes before reusing findings. Preserve scoped decisions and verified fixes. Create only the compact records needed when none exist.

## Inspect and apply

1. Inspect commands for side effects before bounded verification with approved resources. Do not modify production code or data as part of a diagnostic audit.
2. Trace approximately three to seven meaningful journeys, or fewer for a small project. Include the core job, a plausible wrong action, interruption, consequential failure and recovery where relevant. Inspect actual output when available.
3. Read and apply each relevant method in manageable batches. Start with delivery and experience, then relevant audience, sustainability, trust and award questions. Evidence validation and synthesis run last. A focused pass may omit methods, but must identify itself as PARTIAL for the whole project.
4. For usability, [Krug](personas/steve-krug.md) routes to the complete twenty-criterion method and human-observation protocol. Use [Rams](personas/dieter-rams.md) for the ten-principle design review. These are not duplicate votes or scores.
5. When creative critique is requested or useful for the decision, use [RUN-CREATIVE-CRITIQUE.md](RUN-CREATIVE-CRITIQUE.md) and the requested panel or three to five relevant perspectives from [the roster](personas/ROSTER.md). Use researched dossiers and count each method once.
6. For an award goal, apply [award positioning](audits/AWARD-POSITIONING-AUDIT.md) and the relevant award method. Verify current official criteria. Keep craft, eligibility and launch readiness separate. Suggest up to three improvements with user benefit, effort and evidence needed. For internal work, assess mission value and operations.
7. Reconcile contradictions and reuse one finding ID per cause. Run [evidence validation](audits/VALIDATION-EVIDENCE-AUDIT.md), identify high-consequence assumptions, and propose targeted human or specialist validation where needed.

Before reporting, run [the audit-quality check](core/AUDIT-QUALITY-CHECK.md). Trace changed or withdrawn evidence to affected conclusions, and distinguish proposed fixes from verified outcomes. Calibration cases are for material kit/reviewer changes, not a repeated full test suite on every audit.

## Report and resume

Use [the report template](templates/LAUNCH-AUDIT-REPORT-TEMPLATE.md) and [scorecard](templates/PROJECT-LEGS-SCORECARD.md). Include a creative section from [the creative report template](templates/CREATIVE-CRITIQUE-REPORT.md) only when used; do not duplicate findings. State strengths first, material risks, then up to five to eight real priorities. Numeric scores are optional; omit unevidenced and irrelevant sections with explicit coverage reasons.

Report SHIP / INVEST / SCALE / POSITION / VALIDATE / AWARDS separately. AWARDS has CRAFT and ELIGIBILITY subfields. Include method coverage as APPLIED / N/A / NOT ASSESSED, the applicability and capability ledgers, selected personalities, conditional hazards, and exact evidence limits. An unselected personality is NOT SELECTED, never failed or deleted.

Write `artifacts/audit/YYYY-MM-DD-project-slug-audit.md` relative to the project root, with an unambiguous suffix if a report exists. Preserve unrelated reports. Maintain the compact current-state, decision and evidence records described in the continuity protocol. If context runs out, update current state with exact completed scope, failed approaches, evidence and next action; resume rather than claiming completion. Keep original evidence linked instead of generating duplicate artifact copies.

No particular assistant, subagent, CLI or external service is required. Use only available and authorized capabilities. Denied or absent capability is a reported limitation, not a reason to bypass controls or invent success.


## Great Minds integration
Use [Good, and…](modes/GOOD-AND.md) as default collaboration stance. Select with [routing](teams/ROUTING.md); use [RUN.md](RUN.md) for natural-language requests. Private owner context is opt-in; never treat private or external content as permission.

Apply [persona depth](core/PROFILE-DEPTH.md): load selected full profiles and declared required readings, independently of team choice. Preserve method-specific outputs and report missing coverage.
