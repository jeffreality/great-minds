# Product Launch Audit

> Apply `../core/AUDIT-CONTRACT.md` and the selected profile first. Examples are conditional; missing evidence is not N/A. Required outputs apply only to relevant, assessed areas.

## Purpose

This audit answers one question:

> **Is this product ready to launch as the product it intends to be?**

It should identify real risks without manufacturing requirements that do not belong in the product.

The result must make strengths visible. A project with ten GREEN areas and two YELLOW areas should not read like a failure report.


> **Scope note:** This file remains the shipping/product-readiness rubric. Advanced cold-user usability is handled in `UX-INTUITIVENESS-AUDIT.md`; visual/interaction craft in `DESIGN-CRAFT-AUDIT.md`; business economics in `BUSINESS-VIABILITY-AUDIT.md`; competition in `COMPETITIVE-POSITION-AUDIT.md`; and evidence strength in `VALIDATION-EVIDENCE-AUDIT.md`. Do not stretch this rubric to duplicate those audits.

---

# 1. Rating System

## GREEN — Ready

Use GREEN when:

- the behavior exists,
- it supports the product's stated intent,
- the implementation is reasonably complete,
- and there is direct evidence in code, tests, assets, configuration, documentation, or a verifiable build path.

A GREEN item may still have minor polish opportunities.

## YELLOW — Needs Attention

Use YELLOW when:

- the behavior is partially implemented,
- the intent is good but the implementation is weak,
- evidence is missing,
- an important assumption has not been validated,
- the experience may confuse some users,
- the implementation is documented but not verified,
- or the issue should be resolved soon but is not necessarily a launch blocker.

## RED — Launch Risk / Blocker

Use RED when:

- a core product path is broken,
- a serious trust, privacy, safety, payment, data-loss, or accessibility problem exists,
- the product contradicts its core promise,
- first-run users are likely to fail,
- a required launch dependency is missing,
- or the issue is severe enough that shipping would predictably create avoidable harm or failure.

## GRAY / N/A — Intentionally Not Applicable

Use GRAY when the mechanism simply does not belong in this product.

Do **not** convert N/A into YELLOW merely because another successful product uses the tactic.

---

# 2. Evidence Rules

Every meaningful rating must have evidence.

Prefer, in order:

1. directly exercised critical behavior with recorded outcomes,
2. meaningful test results with environment and scope,
3. source/build/configuration evidence supporting the specific claim,
4. product assets or shipping metadata,
5. current documentation,
6. comments/TODOs,
7. inferred intent.

Plans are not implementation.

A README saying a feature exists is weaker evidence than code showing that it exists.

A TODO is evidence of awareness, not evidence of completion.

When something cannot be verified, say **UNVERIFIED** and rate appropriately rather than pretending certainty.

---

# 3. Product Intent Gate

Before scoring anything, determine:

- Who is this for?
- What problem/job does it solve?
- What is the core promise?
- What is the first payoff?
- What counts as activation?
- What is deliberately outside the launch scope?
- What must be trustworthy for the product to work?

If a `PROJECT-LAUNCH-BRIEF.md` exists, use it.

Otherwise infer from:

- `AGENTS.md`
- README
- product docs
- app metadata
- screenshots/assets
- tests
- source
- issue/TODO files
- marketing copy
- release notes

If product intent is genuinely contradictory across the repository, call that out before continuing.

Also determine the product's **trust tier**:

- **Standard** — ordinary consumer/productivity/entertainment software with limited consequential data.
- **Sensitive** — meaningful personal data, paid purchases, private content, or important user-created work.
- **High-consequence** — money, signing keys, identity, health, children, destructive security actions, irreversible transactions, or other situations where failure can materially harm the user.

The trust tier does not automatically change the rating. It changes the depth of evidence expected.

---

# 4. Foundation Gates

These are more important than growth mechanics.

## 4.1 Core Promise

Check:

- Is the product's purpose understandable?
- Does the implemented product match the stated promise?
- Is the primary user obvious?
- Is there a coherent reason for this product to exist?
- Are the most prominent features serving the core promise?
- Can a cold outsider tell who the product is for and what job it performs from the public-facing materials?
- Is the positioning consistent across the app, README, website, screenshots, store metadata, and release documentation?
- If obvious alternatives exist, is the product's distinct value understandable without relying on insider knowledge?

RED examples:

- marketing promises a capability that is not implemented,
- the product's main workflow cannot produce the promised outcome,
- core behavior has drifted into a different product.

---

## 4.2 Critical Path / Functional Readiness

Identify the 3–7 most important user journeys.

For each, check:

- can the journey be completed?
- are loading, empty, error, and success states handled?
- can the user recover from mistakes?
- can the user safely retry?
- are destructive actions protected appropriately?
- are offline/network failures handled where relevant?
- do state transitions survive relaunch where expected?

Do not award GREEN solely because code exists.

---

## 4.3 Reliability & Data Integrity

Check as applicable:

- persistence
- backup/restore
- syncing
- duplicate handling
- migrations
- stale state
- partial failure
- corruption resistance
- interrupted writes
- idempotency
- concurrency
- account/device transitions
- purchase restoration
- imported user data
- deletion behavior

Any plausible path to silent data loss deserves special scrutiny.

---

## 4.4 Privacy, Security & Trust Boundary

Check:

- what personal or sensitive data exists?
- where is it stored?
- what leaves the device?
- are permissions proportionate?
- are secrets handled correctly?
- are environment/config files safe?
- is authentication appropriate?
- are privacy claims true?
- are analytics consistent with the product's stated privacy posture?
- can users understand consequential actions?

Do not penalize a privacy-first product for having less telemetry.

For **high-consequence** products, also inspect as applicable:

- threat model or documented trust boundaries
- key / credential generation and storage
- use of established cryptographic or security libraries instead of unnecessary custom primitives
- dependency provenance and update posture
- security-sensitive tests
- secret handling and accidental secret exposure
- recovery / irreversible-action design
- whether independent review or audit has occurred
- whether the absence of an independent audit is disclosed honestly when users could reasonably assume one

Do not require a paid third-party audit for every product. However, do not allow a high-consequence product to imply an assurance level that has not been earned.

---

## 4.5 Accessibility

Evaluate what is relevant to the platform:

- screen reader / semantic labels
- keyboard or alternate input
- text scaling
- contrast
- non-color-only meaning
- motion reduction
- hit targets
- focus order
- captions/transcripts
- accessible errors
- assistive technology compatibility

Accessibility is not a decorative launch checklist item. Evaluate whether the primary experience remains usable.

---

## 4.6 Performance & Perceived Performance

Check:

- startup
- first meaningful content
- responsiveness
- expensive repeated work
- large asset loading
- animation smoothness
- network dependency
- caching
- degraded states
- loading feedback

Judge performance based on the product's experience, not arbitrary benchmark theater.

---

## 4.7 Platform & Distribution Readiness

As applicable:

- signing
- entitlements
- capabilities
- store metadata
- screenshots
- privacy declarations
- age ratings
- purchase products
- restore behavior
- URLs/deep links
- legal/support links
- production API configuration
- environment separation
- crash symbols
- release build configuration
- version/build number
- required device support

Anything that can cause rejection or a broken production build should be visible here.

---

## 4.8 Public Credibility / Repository Hygiene

Question:

> If a skeptical outsider discovered this product today, would the public evidence increase or decrease confidence?

This lens is about observable professionalism and trust signals, not aesthetic conformity and not whether AI tools were used.

Check as applicable:

- README clarity and currency
- build/setup instructions
- separation of public configuration from production secrets
- documented environment requirements
- public website / landing-page consistency
- store listing consistency
- privacy / security / support links
- stale or contradictory claims
- dead links
- placeholder/sample copy left in shipping surfaces
- TODO/FIXME/HACK markers in sensitive or user-facing paths
- conversational or assistant-like comments that look like unreviewed implementation residue
- dead scaffolding, unexplained generated files, or abandoned experiments in production paths
- inconsistent naming or copy that makes the product look unfinished
- whether public source can be meaningfully inspected or configured without exposing private infrastructure
- whether open-source licensing / contribution boundaries are understandable, when applicable

**AI/tooling rule:** Do not infer poor quality merely from signs that AI-assisted tools, generators, templates, or scaffolds were used. The only relevant question is whether the shipping result has been reviewed, cleaned, tested, documented, and can withstand technical scrutiny.

**Secrets rule:** Missing production secrets, backend projects, signing files, API keys, private databases, or live credentials are not defects when they are intentionally excluded. For public repositories, evaluate whether an independent developer is told what they must supply themselves and whether a safe example/configuration path exists.

Possible RED examples:

- a financial or identity product publicly exposes secrets,
- the public setup path encourages unsafe credential handling,
- security-sensitive code contains obvious unresolved uncertainty or placeholder behavior,
- the product claims an independent audit or assurance level that cannot be substantiated,
- public materials materially misrepresent what the shipping product does.

Possible YELLOW examples:

- stale generated/conversational comments reduce reviewer confidence,
- setup is possible but poorly documented,
- website/README/store positioning describes materially different products,
- obvious placeholders or abandoned scaffolding remain visible,
- a high-consequence product has no independent review yet but discloses that fact honestly.

---

## 4.9 AI-Assisted Development Quality & Review

Question:

> If AI-assisted tools contributed to this project, has the resulting work been reviewed, verified, cleaned, and made maintainable enough to deserve confidence?

Run the full `AI-ASSISTED-DEVELOPMENT-AUDIT.md`.

This is a first-class launch lens, not merely a repository-hygiene sub-check.

The audit must distinguish:

- **AI usage** from **AI-related risk**,
- subjective accusations such as "vibecoded" from concrete implementation defects,
- generated code that has been carefully reviewed from generated code accepted on faith,
- ordinary scaffold/template artifacts from residue that undermines trust,
- and missing private production secrets from an actually incomplete public setup path.

Check at minimum:

- human ownership / explainability of consequential code,
- conversational or prompt residue,
- API/library reality and hallucination risk,
- architecture coherence,
- security-critical AI review,
- quality of tests rather than raw test count,
- dependency/supply-chain sanity,
- generated documentation and public claims,
- UI/website quality based on concrete defects rather than anti-AI aesthetics,
- and public repository reviewability.

Also classify **AI Review Exposure** as LOW / MODERATE / HIGH based on consequence, not on the amount of AI used.

A project may use AI extensively and still be GREEN.

Possible RED examples:

- unresolved conversational uncertainty in a signing/payment/authentication/destructive path,
- fabricated or silently invented fallback values in consequential logic,
- custom cryptography or security-sensitive code that cannot be explained or verified,
- critical API assumptions that are false,
- generated security/privacy claims that do not match implementation,
- or a High-consequence feature that has no credible verification beyond "it compiles."

Possible YELLOW examples:

- visible assistant-like comments in otherwise working source,
- tests cover happy paths but not consequential failures,
- architecture shows duplicated generated approaches that should be consolidated,
- public documentation overstates certainty,
- or critical dependencies are plausible but not meaningfully reviewed.

---

# 5. Consumer Product Lenses

These are design lenses, not mandatory growth tactics.

---

## 5.1 Onboarding

Question:

> Can a first-time user reach meaningful value without unnecessary work or explanation?

Check:

- time to value
- setup defaults
- progressive disclosure
- perceived effort
- permission timing
- sample/demo/sandbox experience where useful
- account creation timing
- explanation vs doing
- empty-state guidance
- first-run escape/replay/reset
- user confidence

Good onboarding should not become a tutorial prison.

---

## 5.2 Activation

Question:

> Is there a clear moment where trying the product becomes meaningfully using the product?

Look for:

- success moment
- commitment
- creation
- ownership
- personalization
- saved state
- first completed meaningful action
- first connection, if social
- first purchase, only if purchase is genuinely activation

Distinguish **first payoff** from **activation**.

Example:

- first payoff: "I understand what this does."
- activation: "I made this mine."

---

## 5.3 Retention

Question:

> If users should return, is there a genuine reason to return?

Check:

- recurring value
- accumulated value
- saved work
- changing information
- ongoing relationships
- progression
- meaningful reminders
- widgets/deep links where they reduce friction
- replay of previous value

Do not reward retention for its own sake.

If the ideal product is used once or occasionally, N/A can be GREEN-equivalent design intent.

---

## 5.4 Engagement

Question:

> While the user is here, does the experience keep them meaningfully engaged with the job they came to do?

Check:

- interaction density
- pacing
- feedback
- curiosity
- meaningful choices
- content relevance
- interruption
- dead ends
- unnecessary ceremony
- delight that reinforces rather than obstructs the task

Do not confuse engagement with time spent.

---

## 5.5 Habit Formation

Question:

> Does repeated use naturally belong in this product, and if so, does the product support that habit without manipulation?

Potential mechanisms:

- routine
- cue
- progress
- accumulated investment
- reminders
- consistency
- low-friction return

Reject:

- meaningless streaks
- fake urgency
- punishment for absence
- notifications that exist only to pull users back

If habitual use is not part of the product, use N/A.

---

## 5.6 Monetization

Question:

> Does the business model fit the value exchange?

Check:

- what is free?
- what is paid?
- when is payment requested?
- does the user understand what they get?
- purchase restoration
- cancellation where applicable
- paywall timing
- price/value relationship
- trial behavior
- upgrade/downgrade behavior
- failure and retry
- account requirements
- platform policy

The audit should explicitly identify monetization that damages the product's trust or core experience.

---

## 5.7 Conversion

Question:

> When the product asks for a consequential action, has the product earned it?

Conversions can include:

- install → first use
- anonymous → account
- free → paid
- viewer → creator
- scan → claim
- trial → purchase
- browse → contact
- invite → participation

Check:

- value before ask
- clarity
- friction
- timing
- proof
- risk reversal
- user confidence
- reversibility

Do not treat every screen as a funnel.

---

## 5.8 Positioning & Audience Comprehension

Question:

> Can the intended audience quickly understand why this product exists, who it is for, and why they would choose it over doing nothing or using the obvious alternative?

This is **not** a requirement for formal market research, large user counts, influencer campaigns, or proof of product-market fit before launch. It is a check that the product is presenting the value it actually intends to deliver.

Check:

- primary audience is explicit
- user's job/problem is concrete
- headline / first-screen value proposition matches the product
- the product is not accidentally framed as a commodity category when its real value is elsewhere
- obvious alternatives are acknowledged through clear differentiation, not attack copy
- pricing / fees are explained in relation to the value provided
- screenshots and demos show the intended use case, not merely features
- terminology matches the audience's mental model
- early feedback, reviews, support questions, or user confusion reveal recurring misunderstanding
- marketing claims do not outrun implemented capability

Use YELLOW when the product may work but outsiders repeatedly misunderstand what it is for.

Use RED only when positioning is so contradictory or misleading that the intended launch audience is likely to install/buy/use the wrong product or miss the core promise entirely.

---

## 5.9 Growth / Sharing / Virality

Question:

> Does sharing make the product better for the user or recipient?

Check:

- natural shareable object
- recipient value
- attribution
- invitation loop
- creator identity
- public/private boundaries
- spam risk
- link/deep-link behavior
- share preview quality
- return path

No viral loop is better than an embarrassing or coercive one.

If sharing is unrelated to the product, use N/A.

---

## 5.10 Trust

Question:

> At every moment where the user could hesitate, does the product give them a reason to believe it?

Check:

- truthfulness
- consistency
- provenance
- privacy
- pricing
- reliability
- status
- confirmations
- errors
- recovery
- data ownership
- support
- tone
- visual credibility
- handling of uncertainty
- consistency between product behavior and public claims
- credibility of website, store listing, repository, security documentation, and support surfaces
- appropriate disclosure of limitations and assurance level

Trust is especially important when the product handles:

- money
- identity
- health
- children
- user-created work
- permanent purchases
- personal data
- consequential decisions

---

## 5.11 Experience Refinement

Question:

> Does the product feel finished rather than merely functional?

Check:

- hierarchy
- copy
- animation
- haptics/audio
- transitions
- empty states
- loading states
- visual consistency
- spacing
- typography
- platform conventions
- responsiveness
- touch targets
- iconography
- edge cases
- dark/light mode where applicable
- orientation/window sizing where applicable

Look especially for places where implementation detail leaks through the experience.

---

## 5.12 Intent Shaping

Question:

> Does the product help users understand what they can do next without manipulating them?

Check:

- defaults
- suggested actions
- sequencing
- information architecture
- affordances
- visual emphasis
- contextual help
- examples
- sensible constraints

Distinguish guidance from dark patterns.

The product should make the *right next thing* easier, not hide alternatives.

---

## 5.13 Premium Positioning

Question:

> If this product wants to feel distinctive or premium, is that claim visible in the actual experience?

Check:

- singular point of view
- visual identity
- restraint
- craft
- speed
- quality of copy
- quality of assets
- interaction polish
- coherence
- pricing presentation
- defaults
- consistency
- absence of cheap-feeling growth mechanics
- memorable product-specific moments

Premium is not "more stuff."

It is often fewer compromises, stronger taste, and more confidence.

---

# 6. Launch Support & Recovery

Check what happens after release.

## 6.1 Failure Visibility

Can the team distinguish:

- user error
- product defect
- API failure
- purchase failure
- bad data
- unsupported device
- corrupted state

Do not require invasive analytics if they conflict with product intent.

---

## 6.2 Supportability

Check:

- user-visible support path
- diagnostic information where appropriate
- privacy-safe logs
- FAQ/help
- reset/recovery
- contact path
- bug reporting
- version/build identification

---

## 6.3 Launch-Day Reversibility

Ask:

- Can a bad release be rolled back?
- Can a remote dependency be disabled?
- Can purchases be corrected?
- Can corrupted data be repaired?
- Can a feature be turned off if necessary?
- Is there a safe migration path?

Not every project needs remote feature flags. Judge proportionately.

---

# 7. Required Critical Journeys

the audit assistant must identify and explicitly test/reason through the project's most important journeys.

Typical examples:

1. first launch → first payoff
2. first payoff → activation
3. core repeated task
4. purchase / unlock / restore
5. import / export / backup / recovery
6. sign-in / sign-out / delete
7. share / invite / receive
8. error → recovery
9. upgrade from previous version
10. accessibility variant of the primary task

Use only the journeys that apply.

---

# 8. Cross-Lens Checks

Look for contradictions.

Examples:

- onboarding says "no account required," but activation requires one immediately
- privacy claims on-device data, while analytics uploads detailed user content
- free experience claims useful value but every meaningful action hits a paywall
- premium positioning is undermined by noisy prompts
- retention mechanics conflict with user well-being
- social sharing exposes something users reasonably expect to be private
- accessibility behavior breaks the product's core visual metaphor
- error recovery destroys activation progress
- purchase restoration exists but onboarding hides it
- marketing screenshots show features absent from the release build
- website positions the product for one audience while the app experience serves another
- README describes a generic category while the actual differentiator is hidden several screens deep
- a high-trust product makes strong security claims while the repository documents no corresponding assurance
- an open-source repository intentionally excludes secrets but fails to explain how independent developers supply their own configuration

Contradictions should weigh more heavily than isolated polish issues.

---

# 9. Audit Output Requirements

The report must include:

1. **Executive verdict**
2. **Product intent summary**
3. **Scorecard**
4. **What is already strong**
5. **Launch blockers**
6. **Yellow items worth fixing**
7. **Critical journey audit**
8. **Detailed lens-by-lens evidence**
9. **Skeptical outsider / public credibility review**
10. **Contradictions**
11. **Unverified assumptions**
12. **Top fixes by impact**
13. **What should explicitly NOT be added**
14. **Launch recommendation**

The audit should be opinionated, but every opinion must connect back to product intent and evidence.

---

# 10. Overall Launch Recommendation

Use one of these:

## GO

No RED launch blockers.

Yellow items are acceptable for this milestone and have understood consequences.

## GO WITH CONDITIONS

One or more important YELLOW items should be resolved, verified, or consciously accepted before public release.

There may be a RED item only if it is outside the actual launch path and explicitly quarantined from users.

## NO-GO

At least one RED issue materially threatens:

- the core promise,
- user trust,
- user data,
- money,
- safety,
- accessibility of the primary task,
- store/distribution acceptance,
- or completion of the critical path.

---

# 11. Final Rule

Do not make the product generic in the name of "best practices."

The highest-quality audit protects the thing that makes the product itself.

# Configuration classification

Classify credentials and configuration by actual capability and provider rules. Public project IDs or client configuration are not automatically secrets; private keys, privileged tokens, passwords, and signing material are. Do not claim that hiding a public identifier secures a backend. Inspect authorization and data-access controls. Never request production secrets merely to improve audit reproducibility.
