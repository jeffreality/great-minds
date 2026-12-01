# Enterprise value, adoption, and operational readiness

Apply `../core/AUDIT-CONTRACT.md`. Use for internal tools, services, research pilots, and managed deployments. These are proposed review dimensions, not company policy or operational approval.

## Purpose and users

Identify users, affected non-users, sponsor, funding owner, service owner, support owner, and decision rights from actual evidence. Do not invent named approvers. Distinguish learning prototype, supervised pilot, production deployment, and broad rollout. A successful demo does not establish readiness for operational reliance.

## Business value without invented sales

Compare the proposed workflow with current work, reuse, purchased alternatives, and doing nothing. Use measurable outcomes: task success, elapsed time, rework, error frequency, service reliability, employee effort, customer impact, training burden, or learning value.

For a time-saving hypothesis:

`annual capacity hours = eligible tasks/year × adoption fraction × observed minutes saved/task ÷ 60`

`illustrative capacity value = capacity hours × agreed loaded hourly cost`

`net annual value estimate = evidenced benefit − incremental operating/support/change costs`

Capacity value is not cash savings unless finance/operations evidence shows realizable cost reduction. Do not double count time and throughput gains. Identify data sources, baseline, sampling, attribution limits, sensitivity, and unknown inputs. Include implementation, integration, transition, training, support, devices, licensing, and retirement costs. A learning pilot can have a bounded learning goal instead of immediate ROI.

## Operational scenarios

For each relevant scenario capture detection, user-visible state, safe response, owner/escalation path, recovery, and evidence:

- identity/role boundary, access change, revocation, or shared-device handoff;
- stale or contradictory data and source-of-truth ambiguity;
- timeout, lost connection, partial success, duplicate request, retry, and concurrency;
- interruption, shift/task handoff, and resumed work;
- peak load or degraded dependency;
- audit trail and privacy-safe diagnosis;
- rollout, rollback, migration, and decommissioning;
- customer/employee impact when the system is unavailable.

Set service/recovery targets with actual owners and system consequence. No invented universal uptime, RTO, RPO, response-time, or retention requirements. Evaluate accessibility and novice-to-interface usability without pretending trained professionals should not need domain training.

## Adoption and process fit

Observe work as done, including handoffs, exceptions, shortcuts, physical context, interruptions, and alternate tools. Required usage is not evidence of satisfaction or effectiveness. Ask whether rollout removes work or adds duplicate entry and workarounds. Identify realistic enablement, support, and feedback paths. Baseline the current workflow before claiming improvements.

## Architecture and assurance

Evaluate architecture fit, API/data contracts, identity, dependencies, service ownership, observability, maintainability, portability, and support documentation. Map evidence to actual supplied organization standards. Missing policy documents are an evidence gap; never fabricate their contents or claim compliance. Applicable security, privacy, legal, architecture, and domain reviews remain with their real owners.

If runtime AI influences outcomes, inspect evaluation data, error costs, groundedness, privacy, prompt-injection/data-boundary risks, human review or escalation, override, drift, and fallback proportionately. This differs from merely using AI to write code.

## Output

Milestone and service boundary; stakeholder/ownership table; baseline and business-value model; build/buy/reuse analysis; task and failure/recovery matrix; adoption evidence; supplied-policy mapping; required review gaps; and separate PILOT / PRODUCTION / SCALE recommendations with named owners only where known.

Keep safety-critical or regulated-operational relevance conditional on actual system use. An airline marketing site does not inherit aircraft-system requirements. A tool affecting operational decisions cannot be marked safe merely because a UI audit passes.
