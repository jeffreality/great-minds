# Validation Evidence / Assumption Audit

> Apply `../core/AUDIT-CONTRACT.md` and the selected profile first. Examples are conditional; missing evidence is not N/A. Required outputs apply only to relevant, assessed areas.

## Core question

> **What do we actually know, what are we merely inferring, what are we assuming because we want it to be true, and what is the cheapest credible experiment that could change the decision?**

This audit exists to prevent a sophisticated report from becoming a sophisticated echo chamber.

---

# 1. Evidence classes

Classify every major project claim as one of:

### PROVEN

Bound this label to the observed sample, build, context, and date. It never means universally proven or a causal inference from observational data.
Observed real-world user/business outcome or repeated production behavior.

Examples: actual paid conversions, observed task success, production retention, fulfilled orders.

### VERIFIED
Directly tested implementation/artifact behavior.

Examples: build/test proves restore works; inspected screen confirms layout; API response verified.

### RESEARCH-SUPPORTED
Credible external evidence supports the claim but this project's behavior is not directly proven.

### INFERRED
Reasonable conclusion from incomplete signals.

### ASSUMED
Belief supplied by the project/team or adopted for planning without validation.

### UNKNOWN
Insufficient evidence even for a useful inference.

Do not let writing confidence upgrade the evidence class.

---

# 2. Build the assumption ledger

Capture material assumptions across:

- user problem;
- audience;
- comprehension;
- activation;
- retention/return behavior;
- willingness to pay/support;
- pricing;
- distribution/reachability;
- competitive differentiation;
- trust;
- technical feasibility;
- operating cost;
- legal/IP eligibility;
- partner/platform dependency;
- award/crowdfunding assumptions;
- founder/team execution assumptions;
- any project-specific claims that could change SHIP or INVEST.

For each record:

- hypothesis;
- evidence class;
- evidence;
- confidence;
- consequence if false;
- cheapest credible test;
- pass threshold;
- failure threshold;
- decision affected;
- owner if known;
- status.

---

# 3. Evidence debt

Identify claims that are carrying disproportionate project weight despite weak evidence.

Examples:

- “people will understand this immediately” with no cold-user test;
- “there is a market” based on social likes;
- “the proposed price is cheap” with no pricing evidence;
- “Apple will like this” based on platform novelty;
- “the audience is huge” based on broad demographics;
- “we can grow organically” without a reachable channel;
- “this feature is safe” because tests pass happy paths.

Rank evidence debt by **decision impact × uncertainty**, not by ease of testing.

---

# 4. Behavioral evidence hierarchy

Prefer evidence that costs the user something.

Roughly stronger signals include:

- completed purchase/pledge/deposit;
- repeated voluntary use;
- referral/introduction;
- completed task under observation;
- application/commitment;
- waitlist with confirmed high intent;
- substantive reply to targeted outreach;
- click-through/action;
- signup;
- stated preference/survey;
- like/view/impression.

Context matters; do not turn this into a universal numeric hierarchy.

---

# 5. Falsification requirement

For each core premise, actively formulate evidence that would make us reduce investment or stop.

Good hypotheses are falsifiable.

Bad:

> People will eventually understand it once awareness grows.

Illustrative formative threshold, not statistical proof or a universal safety gate:

> At least 4 of 5 cold target users complete the core task without coaching within 3 minutes; 2 or fewer is a failure requiring UX revision.

---

# 6. Cheapest credible experiment

Experiments should answer a decision, not generate activity.

For each proposed test specify:

- hypothesis;
- target segment;
- method/channel;
- sample/outreach count;
- exact behavioral metric;
- success threshold;
- failure threshold;
- ambiguous zone;
- expected cost;
- expected time/effort;
- what decision changes.

Do not use surveys when observable behavior can be tested cheaply.

---

# 7. Measurement readiness

For every important validation test, ask how the outcome will actually be observed.

Possible evidence can include:

- direct moderated observation;
- task-completion logs;
- privacy-respecting analytics;
- sales/payment data;
- support tickets;
- manual counts;
- store/platform metrics;
- survey only when behavior cannot answer the question.

Do not require analytics merely for their own sake. A privacy-first product can validate manually or locally. But if the project says a hypothesis will be tested, there must be a credible measurement path.

Flag metrics that are easy to collect but do not answer the decision.

---

# 8. Pre-mortem

Assume the project has failed 12–24 months from now.

Identify the 5–10 most plausible reasons.

Then ask:

- Which were visible today?
- Which could be tested now?
- Which can only be mitigated?
- Which are existential vs recoverable?

Avoid generic entries such as “bad marketing.”

---

# 9. Unknown-unknown scan

Search for areas the existing project narrative may be ignoring:

- user who does not share our mental model;
- legal/rights blocker;
- accessibility interaction conflict;
- cost at scale;
- operational burden;
- platform policy;
- safety/trust consequence;
- competitor response;
- supply dependency;
- distribution bottleneck;
- localization/cultural mismatch;
- support burden;
- founder/team attention constraint.

Do not manufacture risk; identify plausible blind spots with evidence.

---

# 10. Decision gates

Translate the ledger into explicit gates.

At minimum provide:

### Before SHIP
What must be verified before release?

### Before INVEST MORE
What must be behaviorally validated before another meaningful block of time/money is committed?

### Before SCALE
What evidence is required before paid growth, manufacturing, hiring, major infrastructure, or significant public claims?

### STOP / PIVOT triggers
What evidence would justify stopping or materially changing direction?

---

# 11. Required output

Produce:

1. Overall evidence confidence: HIGH / MEDIUM / LOW.
2. Evidence-class summary counts.
3. Up to 10 assumption ledger sorted by decision risk.
4. Highest evidence debts.
5. Strongest already-proven facts.
6. 5–10 project pre-mortem reasons.
7. Cheapest validation experiments.
8. Measurement readiness / instrumentation gaps.
9. Before-SHIP gate.
10. Before-INVEST-MORE gate.
11. Before-SCALE gate.
12. STOP/PIVOT triggers.
13. Claims the project should stop stating as fact until validated.

# 12. Freshness, corrections and dependent conclusions

Use the [evidence register](../templates/EVIDENCE-REGISTER-TEMPLATE.md). For every consequential reused claim, record source/artifact, precise locator, original observation date, last verification, target revision/environment, dependencies, and the findings/decisions/verdicts it supports. Evidence class and confidence are separate from freshness: CURRENT / STALE / WITHDRAWN / UNVERIFIED.

CURRENT means applicable to the scoped target with a reason, not eternally true. Recheck when a relevant implementation, dependency, requirement, audience, environment or time-sensitive official rule changes. No universal expiry interval: a dated interview may still support historical teaching while yesterday's runtime test may not support today's changed build. An unchanged component may reuse scoped evidence with an explicit dependency check rather than rerunning unrelated tests.

When support changes, trace E-ID → dependent F-/D-IDs → report verdicts. Preserve the earlier record, attach the correction or withdrawal, and reassess each affected conclusion. Losing support creates uncertainty unless other evidence establishes failure or success. An active decision is not automatically revoked; flag what warrants revisiting it. Final historical reports stay immutable; the current state and new report identify changed conclusions.

Count underlying observations, not URLs, summaries, imports or agreeing personalities. Popularity, recency, repeated retrieval and assistant self-confirmation never upgrade the evidence class. Capture supporting and contrary evidence, including unresolved scope differences.

For a proposed fix, define the affected task and expected observable improvement before checking it. Mark FIXED-VERIFIED only after appropriate current evidence; otherwise retain FIX PROPOSED or the actual known status. Repeated audit findings should expose a meaningful change or unresolved cause, not manufacture a new issue ID.
