---
schema_version: 1
id: "steve-krug"
name: "Steve Krug"
kind: "person"
origin: "research-informed"
version: "2.0.0"
visibility: "public-cleared"
status: "existing bounded source record; migration did not reread all primary materials"
domains: ["ux", "accessibility"]
aliases: []
activation: "Task clarity, scanning, recoverable action and observed usability."
thinking_signature: {"status": "editorial-hypothesis about the lens, not an assessment of the person", "archetypal_roles": ["Sage", "Everyperson"], "work_strengths": ["task clarity", "navigation", "observed usability"], "lexicon": ["task clarity", "navigation", "observed usability"], "allergies": ["Do not confuse a heuristic review with observed human usability."], "counterweight": "Do not confuse a heuristic review with observed human usability.", "assessment_status": "unknown; no inferred MBTI, CliftonStrengths or Enneagram result asserted"}
source_paths: []
legacy_source_ids: ["personalities/STEVE-KRUG.md"]
legacy_id: "L20"
required_readings: []
embedded_readings: ["reference/USABILITY-COVERAGE.md", "reference/SOURCES.md", "audits/UX-INTUITIVENESS-AUDIT.md", "audits/HUMAN-VALIDATION-PROTOCOL.md", "templates/UX-REVIEW-WORKSHEET.md", "audits/ACCESSIBILITY-INCLUSION-AUDIT.md"]
edition: "depth-first: standalone public dossier"
embedded_sources: ["reference/SOURCE-COVERAGE.md#usability", "reference/PERSONALITY-PRINCIPLE-MAP.md#L20", "reference/USABILITY-COVERAGE.md", "reference/SOURCES.md", "audits/UX-INTUITIVENESS-AUDIT.md", "audits/HUMAN-VALIDATION-PROTOCOL.md", "templates/UX-REVIEW-WORKSHEET.md", "audits/ACCESSIBILITY-INCLUSION-AUDIT.md"]
disciplines: ["ux", "accessibility"]
artifact_types: ["user-journey", "website", "app"]
activities: ["review-usability", "onboarding"]
thinking_approaches: ["task-observation", "experimental"]
capabilities: [{"skill": "task-clarity", "strength": "bounded-application", "reason": "Task clarity, scanning, recoverable action and observed usability.", "limitation": "Do not confuse a heuristic review with observed human usability."}, {"skill": "navigation", "strength": "bounded-application", "reason": "Ask whether a cleaner-looking version would actually be easier to understand. Unlabeled icons, hidden navigation, low-contrast text, or empty space that separates related content can make a minimal interface harder to use.", "limitation": "Do not confuse a heuristic review with observed human usability."}, {"skill": "observed-usability", "strength": "bounded-application", "reason": "Usability consultant and author of Don’t Make Me Think. Task clarity, scanning, recoverable action and observed usability.", "limitation": "Do not confuse a heuristic review with observed human usability."}]
source_coverage: "SK-R01 and SK-R02. Direct inspection of both pages of the observer handout, the complete third-edition chapter 4 and excerpts of chapters 1, 3, 7 and 9. Other chapter mappings are inherited."
maturity: 3
maturity_evidence: {"source_record": "**Source scope:** The supplied kit attributes its usability method to Don’t Make Me Think, Revisited. The current upload includes the method, not the book or its earlier chapter crosswalk. This organization pass does not", "use_case": "Task clarity, scanning, recoverable action and observed usability.", "inspected_source": "**SK-R01 · consulted 2026-12-02.** Both pages of the author’s 2010 observer handout, including the participant-specific recording sheet. The earlier 13-chapter concordance has a separate provenance. [Instructions for Usability Test Observers](https://sensible.com/downloads/instructions-for-observers.pdf)", "worked_application": "**Great Minds worked application (fictional).** For a ticket exchange, two people reached checkout but missed that the original seat would be released. Preserve the rapid search an", "limitation": "**Boundary and validation.** This handout establishes observer practice. It supplies neither prevalence estimates nor a pass threshold for safety-critical tasks.", "second_inspected_source": "[Chapter 4, complete published sample](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf)", "counterexample": "For an ambiguous warranty, put the deciding distinction alongside the choice and keep a way back.", "decision_test": "Observe whether a first-time customer chooses confidently, obtains the correct service path and can correct a mistake."}
connections: [{"kind": "complementary", "persona": "susan-kare", "reason": "Pair task clarity with Susan Kare’s focus on visual symbols, small-scale craft when revising the user journey."}, {"kind": "contrasting", "persona": "jim-henson", "reason": "Test a choice driven by task clarity against Jim Henson’s criteria of character behavior, imaginative play."}, {"kind": "unexpected", "persona": "akio-toyoda", "reason": "Observe one real handoff and identify where an error first becomes visible. Apply this alongside the dossier’s focus on task clarity."}]
processing: {"model": "GPT-6.2-Sol medium fast", "attribution": "assumed"}
---

# Steve Krug: Usability without unnecessary thought

> **Current source-depth correction:** the previously missing September 12, 2026 source concordance has been recovered. It records the earlier review of the introduction and all 13 chapters of the 214-page supplied edition; chapter and page locators are reproduced below. This is a restoration, not a fresh full-book reading. The entire operational usability method, human-validation protocol, worksheet and accessibility method are embedded. Older statements about the missing concordance are superseded.


## Who they are, relevant experience, and why they belong

Usability consultant and author of Don’t Make Me Think. Task clarity, scanning, recoverable action and observed usability.

**ID:** L20  
**Status:** Core method router; the full existing audit is retained.  
**Source scope:** The supplied kit attributes its usability method to Don’t Make Me Think, Revisited. The current upload includes the method, not the book or its earlier chapter crosswalk. This organization pass does not claim a fresh book review. See [coverage](../reference/USABILITY-COVERAGE.md) and [source register](../reference/SOURCES.md).

## Purpose

Make the intended task understandable: people should recognize where they are, what they can do, what happened, and how to recover. Reduce effort created by the interface without pretending to remove necessary professional judgment. Evaluate the actual task and audience rather than prescribing a sparse visual style.

## How to run this personality

Read and apply all relevant criteria in [UX-INTUITIVENESS-AUDIT.md](../audits/UX-INTUITIVENESS-AUDIT.md), including the process and observation sections. Keep the full twenty-criterion coverage ledger. Use [HUMAN-VALIDATION-PROTOCOL.md](../audits/HUMAN-VALIDATION-PROTOCOL.md) for the seven-part observation method and [UX-REVIEW-WORKSHEET.md](../templates/UX-REVIEW-WORKSHEET.md) for findings. This file is a doorway, not a shortened substitute for those methods.

## Original opening questions

1. What question does the interface force the person to answer before their next useful action?
2. What does scanning suggest they will do first, and what happens on the first plausible wrong path?
3. Which convention, label, grouping or location cue would make that choice more obvious?
4. Does extra copy help the decision, or compensate for a confusing control?
5. What observation with appropriate people would resolve the most consequential uncertainty?

## Conditional red flags

Hidden actions; ambiguous state; unexplained choices; lost work; instructions that substitute for understandable controls; coached demonstrations reported as independent success. These require specific artifact evidence, not an imagined average user.

## Counterpressure and experiment

Keep necessary depth and meaningful discovery. A story can be mysterious while its essential controls remain clear. Compare one small revision through realistic tasks; preserve effective paths. Heuristic inspection is not observed usability, and three participants are not statistical certification.

## Output

Reuse UX finding IDs in the combined critique. Record what to preserve, the highest-impact obstacles, a small revision, and the next observation. Never claim Krug personally reviewed the work.

## Principle traceability

See the [L20 principle map](../reference/PERSONALITY-PRINCIPLE-MAP.md) for the relationship between the five opening questions and UX-01–UX-20/HV-01–HV-07, with context and counterexamples. Historical book-page locators are restored in the embedded September crosswalk below; no new independent book reread is claimed.

## Great Minds operating signature

**When to invite:** Task clarity, scanning, recoverable action and observed usability.

**Working vocabulary:** task clarity, navigation, observed usability.

**Watch for:** Do not confuse a heuristic review with observed human usability.

**Counterpressure:** Do not confuse a heuristic review with observed human usability.

**Deliverable:** One artifact-specific strength to preserve, a supported opportunity or material problem, a concrete alternative, and a falsifiable next check. Apply the distinctive questions above; no quota of findings.

**Memory:** Carry forward only approved decisions, observed evidence and verified fixes from the project state. Never fabricate personal recollections, outcomes or actual endorsement.

**Source status:** existing bounded source record; migration did not reread all primary materials. Great Minds adaptations are our own; verify exact attribution before public use.

## Depth and coverage gate

This profile embeds the full usability bundle declared in `embedded_readings`, even when selected manually or as part of a non-UX panel. Read the complete UX and human-validation methods and worksheet, along with the coverage and relevant L20 traceability notes. For a full usability audit, account for UX-01–UX-20 and HV-01–HV-07 explicitly; distinguish applicable, not applicable and not assessed, and never report human observation as performed when unavailable. For a narrow question, explicitly scope the criteria without claiming a full audit. The introductory questions, signature and generic team report are not substitutes for the full method. Source-book coverage is not newly certified: the recovered earlier chapter crosswalk is embedded below, with its historical scope. Verify source locators during future lawful research.

---

# Deep dossier: recovered evidence, methods and applied judgment

## Applied judgment: how to use the 20 criteria without flattening the experience (Great Minds adaptation)

**A first scan is a hypothesis, not a fact about the user.** Inspect a realistic screen before reading its documentation. State which action looks most probable, then follow it, including any wrong path. Record what the user would actually see, what changes, whether work is preserved, and whether recovery is possible. Separate task completion from time, confidence, and subjective preference. Use the intended user's domain expertise; an unfamiliar interface does not imply an unfamiliar job.

**Choices versus clicks.** In a checkout or employee form, a second step can make a consequential choice less ambiguous. Compare meaningful decision effort, waiting, repetition, error rates, and interruption recovery, rather than requiring one tap. If a control needs a paragraph to explain a basic action, compare a clearer label or a visible affordance before adding prose. For complex domain choices, preserve necessary context and safety.

**Navigation as orientation.** Test a deep-link arrival and a return after interruption, not just a carefully coached home-screen tour. Ask the participant to identify the current place, likely next action, path back, and whether they have completed the task. Check local and persistent navigation, browse/search expectations, actual system status, and whether the same labels mean the same thing. Dense expert interfaces can be clearer than sparse menus if grouping and state are legible.

**Mobile and accessibility.** Test actual device constraints, touch targets, keyboard/focus order, assistive-technology paths and meaningful feedback. A static screenshot cannot verify touch, screen-reader behavior, latency, or state. Keep a separate list of untested surfaces. Delight may coexist with efficient action, but never conceal essential state or impose mandatory animation.

**Goodwill and repair.** Walk through an error using only available information and permitted recovery. An interface should not punish someone for missing a hidden requirement, repeat known information, falsely report success, or leave the next step unclear. A useful error gives a truthful cause or limitation, the next available action, and preserved work where feasible. In a serious situation, clear help outranks entertainment.

**Formative testing.** Identify the actual decision to be informed; recruit people who fit the task, not convenient substitutes for expert users. Use neutral task wording without feature names or directions, let participants try the first plausible path, capture observations separately from explanations, then debrief. Distinguish real observed behavior from evaluator prediction. Use a small round to find consequential problems, fix a few things, and observe again. No sample size here is a statistical claim.

**When other perspectives disagree.** Henson or Miyazaki may defend surprise or breathing room; keep intentional discovery when it is the point of the artifact and the basic controls remain evident. Rams may favor subtraction; do not remove essential context to create visual minimalism. Jeffrey Berthiaume may advocate a novel encounter; preserve the payoff but test whether newcomers can reach it. Record the precise trade-off and choose the smallest reversible experiment.

**Deliverable:** a task trace with evidence IDs, criterion-level applicability for UX-01–20 and HV-01–07 when the review is full scope, actual observation vs. hypothesis, a ranked repair set, the strongest decisions to preserve, and the next test. For narrow tasks, scope the ledger rather than inventing coverage. A report alone is not proof of a repaired experience.

---

## Recovered chapter-to-method concordance — September 12, 2026

## Usability: complete chapter coverage

Every chapter is represented. The table maps themes to practical criteria rather than claiming that a finite checklist captures every possible interpretation or guarantees usability. Chapters about testing and organizational practice are integral to the method, not optional decoration around a screen inspection.

| Source location | Principle carried into the review | Operational coverage |
|---|---|---|
| Introduction, PDF 13–20; printed 2–9 | Usability concerns real accomplishment and effort; advice must fit context and does not replace judgment | Contract, profile, UX purpose and method |
| Chapter 1, PDF 21–30; printed 10–19 | Remove unnecessary interface questions; make unfamiliar complexity explain itself | UX-01, UX-04, UX-11 |
| Chapter 2, PDF 31–38; printed 20–27 | People scan, choose plausible paths, improvise mental models, and repeat learned workarounds | UX-02, UX-03, UX-06; worksheet task trace |
| Chapter 3, PDF 39–52; printed 28–41 | Conventions, visual hierarchy, page regions, actionable appearance, reduced noise, scannable content | UX-02, UX-04, UX-05, UX-07 |
| Chapter 4, PDF 53–58; printed 42–47 | Easy-to-interpret choices matter more than an arbitrary number of clicks; help must arrive at the decision | UX-06, UX-11 |
| Chapter 5, PDF 59–64; printed 48–53 | Remove content-free prose and unnecessary instructions while preserving useful meaning | UX-07; H-01, H-10 |
| Chapter 6, PDF 65–94; printed 54–83 | Browse and search; persistent/local navigation; names, current location, breadcrumbs/tabs, and orientation on deep pages | UX-08, UX-09, UX-10 |
| Chapter 7, PDF 95–111; printed 84–100 | Entry pages communicate identity, purpose, benefit, offering, and where to start; competing stakeholder demands can obscure these | UX-10, UX-05 |
| Chapter 8, PDF 113–120; printed 102–109 | No imaginary average user; specific task observation resolves design arguments better than broad preference disputes | UX-16, UX-20; HV-01, HV-02 |
| Chapter 9, PDF 121–152; printed 110–141 | Early recurring lightweight tests, appropriate recruiting, individual tasks, neutral facilitation, observers, prompt debrief, serious-problem selection, small fixes | UX-17, UX-18, UX-19; HV-01 through HV-07 |
| Chapter 10, PDF 153–174; printed 142–163 | Mobile constraints, useful capability, discoverability, learnability/memorability, touch, realistic device testing, performance, and the limits of delight | UX-12, UX-13; HV-02, HV-03 |
| Chapter 11, PDF 175–182; printed 164–171 | Service can spend or preserve goodwill through honesty, effort, help, recovery, and attention to the person's actual concern | UX-14, UX-07, UX-11; H-01 through H-12 as service adaptations |
| Chapter 12, PDF 183–192; printed 172–181 | Accessibility belongs within usability; semantic structure, keyboard access, alternatives, and direct experience matter | UX-15; ACCESSIBILITY-INCLUSION-AUDIT; HV-02 |
| Chapter 13, PDF 193–202; printed 182–191 | Usability as ordinary organizational work: observation, pragmatic advocacy, visible improvements, ethical choices, and humility | UX-20, UX-16, UX-19; HV-05 through HV-07 |

### Nuances preserved deliberately

- Necessary professional judgment is not interface friction. New-to-interface participants are not necessarily domain novices.
- A few predictable steps may be better than one ambiguous decision. Repetition and latency can still make extra steps costly.
- Standard patterns can be excellent; clarity can justify a local exception to consistency.
- Visual simplicity must not conceal actions, reduce readability, or remove useful information.
- A minor self-corrected detour is not automatically a priority; a consequential error cannot be dismissed because it was uncommon in a small sample.
- A formative starting cadence of roughly three people monthly is a practical proposal, not statistical sufficiency, a universal rule, or a scheduled study.
- Broad recruitment can reveal general clarity issues; specialized workflows need appropriate expertise. Small qualitative rounds do not establish population rates.
- Preference, market appeal, observed usability, technical correctness, accessibility coverage, and release assurance are different claims.
- Testing must lead to a small set of real changes and another look. Reports and participant wish lists do not replace that loop.
- Historical mobile tools, browser support, legal claims, metrics, and suggested ways to work around organizational obstacles are not imported as current instructions.

### Explicit modern adaptations

The kit applies these principles to employee tools, APIs, services, authentication handoffs, no-result recovery, interrupted work, truthful saved state, approved handling of research and data, and present-day access methods. These are our operational extensions of clarity, navigation, observation, and goodwill—not claims that the author supplied this exact enterprise checklist.

---

## Embedded question-level source traceability

# Personality principle map

This map makes the existing audit questions traceable without pretending the questions were authored by the named people. It was compiled from the supplied profiles and [source ledger](../reference/PERSONALITY-SOURCES.md), not a new reading of the linked classes or books.

Each row is a bounded **original audit adaptation**. Q1–Q5 refer to the numbered questions already in that personality file; combine the personality ID with Q-number for a stable identifier, for example L06-Q1. The foundation column gives the supporting source ID and inherited locator, or explicitly marks the idea ORIGINAL. It does not upgrade an outline, synopsis or inherited record into direct teaching. Source publication dates, access limits and collaborators remain in the ledger. A project finding still needs independent artifact evidence.

**Source verification:** the thirteen imported creative profiles inherit the ledger's November 14, 2026 source-check date and limits. Mapping them here does not refresh that date. A changed or disputed attribution needs a new source check. Apply [source ingestion](../core/SOURCE-INGESTION.md) and use the [full record template](../templates/PRINCIPLE-RECORD-TEMPLATE.md) for new or materially revised principles.

## L20 — Steve Krug: full-method mapping

Profile: [STEVE-KRUG.md](steve-krug.md). The canonical question IDs remain UX-01–UX-20 in the [full method](../audits/UX-INTUITIVENESS-AUDIT.md), with HV-01–HV-07 in [human observation](../audits/HUMAN-VALIDATION-PROTOCOL.md). The five personality opening questions are introductory prompts, not replacements for the full criteria.

**Support status:** inherited attribution to Don’t Make Me Think, Revisited; the current package does not contain the book or original chapter crosswalk. Exact chapter/page provenance is UNVERIFIED here. The retained operational questions remain usable as original heuristics. Do not present this map as a fresh complete-book review. See [coverage limits](../reference/USABILITY-COVERAGE.md).

| Canonical IDs | Operational principle | Context / counterexample |
|---|---|---|
| UX-01 | Understand purpose, action and state | Necessary professional judgment is not interface friction. |
| UX-02 | Design for scanning | Sustained reading can itself be the task. |
| UX-03 | Expect plausible first choices and imperfect mental models | A harmless recovered detour need not be a defect. |
| UX-04 | Use conventions and justify departures | Consistency should not preserve an unclear choice. |
| UX-05 | Remove noise while keeping signals | Minimalism can hide essential controls. |
| UX-06 | Reduce interpretation effort | Several clear steps can be easier than one ambiguous step. |
| UX-07 | Keep useful words | Editing must preserve disclosures and essential context. |
| UX-08 | Orient users at deep entry points | Not every focused tool needs website navigation. |
| UX-09 | Support appropriate search and browse routes | Tiny information spaces may not need search. |
| UX-10 | Explain purpose and starting paths | Returning expert users may not need repeated onboarding. |
| UX-11 | Clarify input, outcomes and recovery | This workflow translation is not a claimed chapter checklist. |
| UX-12 | Respect constrained devices and contexts | Desktop emulation does not prove touch usability. |
| UX-13 | Support learning and return use | Useful shortcuts must not be the only essential route. |
| UX-14 | Protect goodwill | Empty warmth cannot replace truthful status or effective help. |
| UX-15 | Include access in the task | Automated checks do not establish accessible completion. |
| UX-16 | Resolve debates with meaningful tasks | Preference and usability are different questions. |
| UX-17 | Observe early and repeatedly | A small formative sample is not statistical certification. |
| UX-18 | Facilitate without coaching | Intervene for meaningful risk; record the assistance. |
| UX-19 | Fix consequential problems and retest | A long backlog is not evidence of improvement. |
| UX-20 | Make observation a team practice | An interface review cannot infer personal leadership quality. |

L20-Q1 routes to UX-01/06; Q2 to UX-02/03; Q3 to UX-04/08; Q4 to UX-07/11; Q5 to UX-16–20 and HV-01–07. Every row inherits the source limitation above; no page references are fabricated.

---

## Embedded working material: `reference/USABILITY-COVERAGE.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Usability method coverage and source limits

The supplied folder contains twenty usability criteria and seven human-observation stages. These have been retained, including the process and team-habit criteria, rather than reduced to a short personality card.

The source file referred to `SOURCE-COVERAGE.md` and claimed a crosswalk across all thirteen chapters. The earlier crosswalk has now been recovered as [SOURCE-COVERAGE.md](../reference/SOURCE-COVERAGE.md), which records the September review of all 13 chapters and original page locators. The table below is the method index. This edition restores the prior source record; it did not reread the source book and does not claim new independent full-book verification.

| Method coverage | Criteria | What to inspect |
|---|---|---|
| Understandable purpose and likely behavior | UX-01–03 | Purpose, action/state, scanning, first plausible choice, misconceptions and recovery |
| Conventions and manageable choices | UX-04–07 | Predictable controls, noise, decision effort, useful language |
| Navigation and entry | UX-08–10 | Deep-page orientation, search/browse, entry points and starting paths |
| Real-world task use | UX-11–15 | Forms, outcomes, errors, constrained devices, returning, goodwill, access |
| Evidence rather than opinion | UX-16–18 | Task-based disagreement, early recurring observation, neutral facilitation |
| Improvement as a practice | UX-19–20 | Consequential fixes, retesting, team learning and humane collaboration |
| Observation protocol | HV-01–07 | Decision/cadence, recruitment fit, safe tasks, facilitation, observation, debrief, bounded reporting |

Canonical files: [full usability audit](../audits/UX-INTUITIVENESS-AUDIT.md), [human observation](../audits/HUMAN-VALIDATION-PROTOCOL.md), [worksheet](../templates/UX-REVIEW-WORKSHEET.md), and [Krug personality router](steve-krug.md). The ordinary usability criterion on goodwill remains; it no longer depends on an absent hospitality module.
<!-- END EMBED: reference/USABILITY-COVERAGE.md -->

---

## Embedded working material: `reference/SOURCES.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Sources and boundaries

Checked September 12, 2026. Refresh time-sensitive facts during each actual audit. These sources support method attribution and platform routing, not any project's eligibility, compliance, or quality.

| Source | Supports | Does not establish |
|---|---|---|
| [Vitsœ: Good design](https://www.vitsoe.com/us/about/good-design) | Rams' ten-principle sequence | An official software scorecard or endorsement |
| [Steve Krug](https://sensible.com/) | Author and usability-method attribution | An actual expert review of this kit |
| [Rocket Surgery Made Easy](https://sensible.com/rocket-surgery-made-easy/) | Practical observation-based usability testing | Universal sample sizes or statistical validation |
| [Apple Design Awards](https://developer.apple.com/design/awards/) | Current category names and recognized-work descriptions | Open-entry process, future rules, win probability |
| [Webby judging criteria](https://www.webbyawards.com/judging-criteria/) | 2025/2026 category-specific criteria | Future-cycle requirements or invented scoring weights |
| [Kiro steering](https://kiro.dev/docs/steering/) | Workspace steering, manual inclusion, file references | Installed enterprise version compatibility or tool permission |

The supplied Rams text was treated as inspiration and checked against the primary principle source. Introductory biographical claims were not needed for the audit and are not repeated as verified facts.

This kit's task matrices, software translations, award rehearsals, score anchors, enterprise questions, thresholds, and workflows are original recommendations. They are not official rules from Apple, Webby, Rams, Krug, Kiro, or any employer.

## Organization-pass provenance

The check date above is retained from the uploaded kit, not a claim of fresh web verification. The current usability source boundary is documented in [USABILITY-COVERAGE.md](../reference/USABILITY-COVERAGE.md). Personality sources are in [PERSONALITY-SOURCES.md](../reference/PERSONALITY-SOURCES.md). Recheck current official criteria during an actual award audit.

## Continuity and audit-maintenance additions

See [METHOD-INSPIRATIONS.md](../reference/METHOD-INSPIRATIONS.md) for the seven reviewed projects, exact documentation sections, adopted ideas and limits. These are workflow inspirations, not additional personalities or proof that a particular project passes its audit.
<!-- END EMBED: reference/SOURCES.md -->

---

## Embedded working material: `audits/UX-INTUITIVENESS-AUDIT.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Task usability and intuitiveness audit

Apply `../core/AUDIT-CONTRACT.md`. This is the existing twenty-part usability method adapted from Steve Krug’s Don’t Make Me Think, Revisited. The supplied folder did not include the earlier chapter-to-test crosswalk; see [coverage and source limits](../reference/USABILITY-COVERAGE.md). Operational questions below are original adaptations. Use evidence and context, not rigid stylistic rules.

## What this review should establish

Can the intended person accomplish the intended job without more interface trouble than the job is worth? Can they tell what is happening, choose a sensible next action, recognize the result, and recover? Separate useful decision-making from unnecessary thought about how the interface works. The goal is not to eliminate professional judgment or domain learning.

Review existing work before proposing a redesign. Choose up to three critical tasks for a focused pass; cover additional consequential tasks when scope warrants it. Include a new-to-interface user, a returning user where relevant, a plausible wrong action, and an interruption or failure. Select real roles from evidence, not a fictional average person. Use the worksheet for a compact record.

An expert inspection finds likely difficulties. Observing appropriate people attempt realistic tasks tests whether those difficulties occur and reveals ones inspection missed. Keep those conclusions separate. A project with no participant evidence can receive scoped heuristic findings, never a claim of demonstrated intuitive UX.

## UX-01 — Make purpose, actions, and state understandable

Ask what the person must work out at each step: What is this? Is it relevant? Where do I start? Is this actionable? What does this label mean? Did my action work? What happens next?

Prefer self-evident controls and language. When a genuinely new or complex task cannot be self-evident, make it self-explanatory through nearby, timely cues. Identify necessary questions about the task separately from questions created by the interface. Users should not need a tutorial to recognize the main action or whether their work was saved.

Evidence: inspect actual entry, in-progress, and completion states; record the precise cue supporting understanding. Red flag: an important action or state requires hidden knowledge, especially where guessing has consequences. A screenshot alone leaves behavior unverified.

## UX-02 — Design for scanning

Inspect the page as a set of words, groups, headings, and obvious actions before reading every sentence. Can someone locate what matters and safely ignore the rest? Make important information prominent, related information visibly related, and nested relationships truthful.

Use recognizable regions, descriptive headings, short paragraphs, useful lists, and selective emphasis. Keep a heading visually closer to the content it introduces than to the previous block. Dense professional tools can be usable; judge grouping and scanning, not whitespace fashion. Long-form reading should remain comfortable where reading itself is the task.

Evidence: show which words and regions invite the first plausible action. Red flag: competing visual emphasis or misleading grouping directs attention away from the task or changes the perceived meaning.

## UX-03 — Expect the first plausible choice and imperfect mental models

People often choose the first reasonable path rather than comparing every option. They may get a task done with an incorrect explanation of how the system works and then reuse that workaround.

Trace the plausible wrong path as well as the ideal route. What misconception would make that choice reasonable? Can someone recognize the mistake and return without losing work? Does an apparently successful workaround create repeated effort or silent risk? Do not blame people for failing to discover a more efficient hidden route.

Evidence: observed first choice, detour, recovery, and resulting state, or an explicitly labeled heuristic prediction. Red flag: an easy-to-make choice quietly creates the wrong outcome. A brief, harmless, self-corrected detour is not automatically a defect; frequency and consequence matter.

## UX-04 — Use conventions; make departures earn their cost

Use familiar patterns and words when they fit the task. Standard components are a strength when they make behavior predictable. Depart only when the benefit justifies any learning cost and the result remains understandable.

Maintain useful consistency, but prefer clarity when a particular situation needs a different treatment. Do not enforce identical layouts across different jobs just to satisfy a design rule. Look for links, buttons, tabs, controls, and status indicators whose appearance predicts what they do. Do not depend on hover to reveal that an essential action exists.

Evidence: compare the intended meaning with the convention appropriate to the platform and users. Red flag: a decorative treatment conceals an action or makes noninteractive content look actionable.

## UX-05 — Reduce noise without removing useful signals

Look for visual shouting, competing calls to action, irrelevant promotion, redundant decoration, and poor organization. Every distracting element consumes attention that the task needs. Remove or demote what has no role; preserve signifiers, useful context, necessary detail, and safeguards.

Ask whether a cleaner-looking version would actually be easier to understand. Unlabeled icons, hidden navigation, low-contrast text, or empty space that separates related content can make a minimal interface harder to use.

Evidence: identify the distraction and what it competes with. Propose a small subtraction experiment and the information that must survive. Do not prescribe a universal aesthetic.

## UX-06 — Make choices easy to interpret

The mental effort of a decision matters more than an arbitrary click count. Several predictable steps may be easier than one ambiguous screen. Repeated tasks, slow transitions, and unnecessary data entry can still make extra steps expensive.

Labels should describe users' goals, not require them to understand the company's departments, product taxonomy, account bureaucracy, or implementation. Examine ambiguous role/category choices. Provide short, timely, noticeable guidance if the choice cannot be made obvious through better wording or structure.

Evidence: record the alternatives, the distinction users need, and where that distinction is explained. Red flag: people must guess a consequential category before they know what it means. Do not use a three-click rule or time limit borrowed from an unrelated task.

## UX-07 — Keep words that help; remove words that make work

Remove empty welcome copy, self-congratulation, repeated explanations, and instructions made unnecessary by a better interface. Use direct, task-relevant language. Keep substantive information, meaningful reassurance, necessary disclosures, and context that helps a person decide.

Try improving the control before adding instructions. If explanation is necessary, place a short version at the relevant moment with a clear path to detail. Do not interpret ruthless editing as a required percentage reduction or as permission to remove safety information. Empty reassurance does not help the task.

Evidence: point to exact text and the job it serves or obstructs. Red flag: the task depends on a long instruction block people are likely to skip, or critical information is buried beneath promotional prose.

## UX-08 — Orient people anywhere in the experience

On an arbitrary deep page, can a person identify the product/site, page or task, major sections, local choices, present location, and search if applicable? Can they move toward the right place without reconstructing the whole navigation model?

Inspect primary and local navigation, page names, selected states, and return routes. Destination names should closely match the choices that led there; harmless synonyms are acceptable when their relationship is obvious. Use breadcrumbs where a hierarchy helps, not as a substitute for the rest of navigation. Tabs need a clear active state and meaningful relationship to their content. Do not use color as the only location cue.

Test direct/deep-link entry, browser back where relevant, home or task reset, and return after authentication. Focused forms may remove distracting global navigation while retaining purpose, progress where helpful, help, and a safe exit. Not every tool needs a website-style header or breadcrumbs.

Evidence: inspect representative deep states, not just the homepage. Red flag: a person can reach a valid page but cannot tell where they are or how to continue safely.

## UX-09 — Treat search and browsing as distinct routes

Some people search first; others explore categories. Where discovery is part of the job, inspect both routes. If search is absent, establish whether navigation adequately supports the actual information space; do not demand search for a tiny, simple tool.

When search applies, make its purpose and scope clear with a sensible starting default. Avoid requiring complicated filters or internal category knowledge before showing useful results. Evaluate task vocabulary, result labels, relevance, and refinements. Check empty/no-result states, recovery, and the ability to change the query without starting over. These result-state checks are this kit's application of the underlying navigation principle.

Evidence: realistic queries plus browse tasks, including one plausible vocabulary mismatch. Red flag: people can only find a known item if they already know the organization's terminology or where it lives.

## UX-10 — Make entry points explain the offering and the start

A main entry page should make clear what the service is, what someone can do, why it is useful, and where the important tasks begin. Do not assume brand familiarity supplies this information. New and returning users may need different starts.

Prioritize actual user needs over competing stakeholder demands for prominence. An informative short description can help; a vague aspirational slogan usually cannot. Do not require a tagline on every page or repeat onboarding in frequent employee workflows. A deep link may be the real first impression, so test it too.

Evidence: identify the explicit purpose and primary starting paths, including search or browse when applicable. Red flag: a polished entry page leaves a new visitor unable to say what they can accomplish.

## UX-11 — Make forms, outcomes, and recovery intelligible

Inspect persistent labels, examples, required versus optional input, sensible defaults, useful formatting tolerance, confirmation, errors, partial completion, and saved state. Do not make people remember placeholder text or re-enter information the service already appropriately has.

Ask whether the outcome matches the action's promise. Preserve work when possible. State what went wrong, what remains intact, and how to continue. For consequential actions, necessary confirmation may reduce risk despite adding a step. Compare prevention and recovery with the actual cost of an error.

These checks apply the book's clarity and goodwill principles to current workflows; they are not a separately published chapter checklist. Evidence: exercise one realistic invalid input, interruption, and retry where relevant. Red flag: silent failure, fake completion, lost work, or an unclear consequential action.

## UX-12 — Respect mobile and constrained contexts

Do not assume small-screen users need only a small subset of the service. Prioritize presentation while keeping substantive intended capability reachable. Inspect exact destination preservation across responsive views and authentication, usable text scaling, zoom where appropriate, target size/spacing, visible alternatives to hidden gestures, and interactions that do not depend on hover.

Test on actual supported devices under realistic conditions. Inspect latency and unnecessary transfers where they delay the task; important content should not wait for irrelevant assets. There is no universal performance number in this audit—use the task, devices, measured behavior, and actual requirements.

Evidence: actual device, viewport, input method, connection condition, and outcomes. Observe how the device is held when relevant; recording equipment must not change the interaction being studied. Desktop emulation supports inspection but does not establish real touch usability. Old devices/tools named in the source book are historical examples, not current requirements.

## UX-13 — Support learning and returning

Can a first-time person discover the core behavior, and can someone returning after the expected interval remember enough to continue? Hidden gestures, unexplained icons, and one-time tutorials can fail the second question even when onboarding seemed successful.

Provide findable, replayable, or contextual help where needed. Preserve useful recognition cues, such as visited information or visible workflow state when appropriate. Balance frequent-user efficiency with discoverability; shortcuts should not be the only path to essential actions. Delight can enrich a clear interaction but cannot compensate for confusion.

Evidence: first-use and return-use tasks using a realistic interval or an explicit untested hypothesis. Red flag: completion depends on remembering instruction that is no longer available.

## UX-14 — Protect goodwill through considerate service

People arrive with different patience, stress, confidence, and histories. Repeated small irritations can consume goodwill even if the last task technically succeeds. Prioritize their actual question, especially during disruption, instead of public relations or promotion.

Make important limits, obligations, status, and help easy to find. Ask only for information with a clear purpose. Avoid unnecessary input-format work, blame, evasive explanations, disguised choices, or performative sympathy. Give candid explanations and useful next steps when the service cannot meet a need. Print/export views can be valuable where the actual workflow needs them; they are not universal requirements.

Evidence: trace a stressful or unsuccessful journey, including support. Include the actual help and recovery path in the scoped task review. Red flag: a person must fight the system to learn the truth, get help, or correct an error.

## UX-15 — Include accessibility in task usability

Inspect semantic structure and headings, meaningful labels and names, keyboard/focus behavior, text alternatives, contrast, text scaling, skip routes past repeated content where relevant, and alternatives to essential motion/audio. Decorative content should not create unnecessary assistive-technology noise.

Accessible components and automated checks help but do not prove accessible task completion. Test relevant assistive technologies with appropriate people and expertise. Treat cognitive effort, readability, and error handling as part of access, not merely visual polish. Use `ACCESSIBILITY-INCLUSION-AUDIT.md` for coverage beyond this core lens.

Evidence: same meaningful task using the relevant access method. Record missing coverage as NOT ASSESSED. Do not transfer dated legal or browser claims from the book into a current conformance claim.

## UX-16 — Resolve design debates through tasks

Replace broad preference arguments with a concrete question: can the intended person perform this task in this version with these labels and conditions? Team members, executives, and professional disciplines bring different assumptions; none represents an average user by default.

Use a small prototype or existing version to make the question testable. Distinguish usability from preference, desirability, positioning, and feasibility. Record what decision evidence could change. Do not let seniority, fashionable patterns, or an evaluator's name substitute for observation.

Evidence: decision, competing hypotheses, and discriminating task. Red flag: repeated design argument with no feasible way to learn, or a known observed problem dismissed as personal preference.

## UX-17 — Test early, lightly, and repeatedly

Observe current work before redesign, then test rough concepts, prototypes, implementation, and important revisions. A large study at the end cannot recover every earlier decision cheaply. Use a sustainable cadence rather than waiting for a perfect milestone.

A practical starting proposal is about three participants in a regular monthly session, adjusted to team capacity and task complexity. This is a formative problem-finding practice, not a statistical claim, a universal sufficiency threshold, or a scheduled event created by this file. For specialized tasks, recruit people with the required domain knowledge; broad recruitment may answer general clarity questions but not specialized workflow competence.

Evidence: actual sessions, recurring owner/cadence if agreed, and changes resulting from them. If no sessions exist, propose the smallest useful round without claiming the product failed. Follow `HUMAN-VALIDATION-PROTOCOL.md`.

## UX-18 — Observe without teaching the answer

Use individual task sessions, not focus-group consensus, to find usability problems. Explain that the design is being tested, not the person. Ask for thoughts in their own words, give a realistic goal without interface labels that reveal the route, and remain patient and neutral.

Observe before helping. Use nonleading prompts; do not defend the design. Intervene for distress or meaningful risk, or when continued struggle adds no learning, and record the assistance. Observers should not coach. Capture what happened separately from the participant's explanation and the reviewer's interpretation.

Evidence: task wording, participant fit, observation notes, assistance, and limitations. Red flag: a coached demonstration is reported as independent task success. Recruiting and recording require actual authorization and applicable consent/data practices.

## UX-19 — Fix the consequential problems you can address

After observation, have the team identify and compare serious problems while evidence is fresh. Prioritize impact on meaningful tasks, repeat burden, exclusion, recovery, and risk—not vote count, participant wish lists, or how easy a cosmetic fix would be.

Choose a small, realistic set of improvements with owners and a next verification. Consider a small edit or subtraction before a redesign or new feature. Avoid piling explanations onto a confusing interface. Preserve effective paths. A harmless detour can be left alone; a rare dangerous mistake cannot be dismissed because most participants succeeded.

Evidence: problem-to-action trace and retest results when available. Red flag: a long report or backlog replaces a concrete fix-and-learn loop. Report concise decisions, not exhaustive session transcripts.

## UX-20 — Make usability an ordinary team habit

Make observed work visible to the people who design, implement, support, and decide. Invite learning with humility; do not use the audit to embarrass colleagues. Tie improvement proposals to actual task outcomes and the organization's goals without invented return-on-investment claims.

Inspect whether teams can run approved lightweight reviews, hear uncomfortable feedback, and revisit fixes. Respect existing research, security, employee, and customer arrangements; do not copy suggestions about bypassing approvals or using personal accounts/tools. Mandatory usage is not evidence of ease. Reject manipulative patterns even if they improve a local conversion metric.

Evidence: decision records, observation participation, owners, and examples of resolved findings. An interface audit can identify missing process evidence but cannot infer individual leadership quality.

## Required output

Produce a concise decision report using `../templates/UX-REVIEW-WORKSHEET.md` and the shared report template. Include:

- Tasks, participants or inspection method, revision/environment, and coverage limits.
- What works and should be preserved.
- The highest-impact question marks, misleading choices, repeated effort, and recovery problems, with stable finding IDs.
- A compact UX-01 through UX-20 coverage ledger; N/A and unassessed areas need a reason. Process criteria may be unassessed even when screens were inspected.
- Up to three prioritized changes for a focused round, with owners if known and a task-based retest.
- A scoped HEURISTIC or OBSERVED conclusion and the next learning step. No claim of universally correct UX or release readiness from this module alone.
<!-- END EMBED: audits/UX-INTUITIVENESS-AUDIT.md -->

---

## Embedded working material: `audits/HUMAN-VALIDATION-PROTOCOL.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Lightweight usability observation and improvement

Apply `../core/AUDIT-CONTRACT.md`. This protocol operationalizes UX-16 through UX-20. It is a proposed research method, not authorization to contact participants, record employees, or run transactions. Use the team's approved arrangements. Do not substitute simulated people for human evidence.

## HV-01 — Start with a decision and a sustainable rhythm

State what the team needs to learn and which design decision could change. Observe the existing workflow before redesign when possible; rough sketches and prototypes can answer early questions. Do not wait for a nearly finished release.

Propose a recurring, modest session the team can sustain: approximately three individual participants in a morning each month is one starting pattern from the book. Adjust for cadence, task length, complexity, available people, and consequential uncertainty. Repeated small rounds support iteration; they do not guarantee discovery of every problem. No minimum headcount alone proves readiness, and this document does not schedule sessions.

For a focused round, choose up to three meaningful tasks that fit the session. Include a frequent task and an uncertainty, exception, or recovery task where relevant. A critical or specialized risk may need dedicated validation with suitable expertise beyond a lightweight round.

## HV-02 — Choose people and conditions that answer the question

Record the intended role, domain knowledge, familiarity with the interface, access needs, relevant device, and context. Someone new to the interface may still need professional training for the underlying job. Recruit flexibly for ordinary language/navigation questions, but do not use convenient nonexperts to validate expert decisions or claim employee workflow fit.

Plan inclusion across relevant needs over successive rounds. Avoid treating demographic identity as a proxy for skill or disability. Use an appropriate baseline or alternative where the decision is comparative. Record sample limitations. Actual customer/employee recruitment follows existing authorization and research practices; drafting a study is not permission to send invitations.

## HV-03 — Prepare realistic, safe tasks

Give a goal and necessary context in ordinary task language, without telling the person which menu, button, or page to choose. If a label itself is under test, avoid putting that label into the task wording. Use plausible authorized test records and meaningful situations. Personalize context where helpful without collecting unnecessary sensitive information.

Write down the successful outcome, how it will be observed, and any safe stop condition before the session. Include likely wrong input, interruption, or failure if these are part of the question. Test prototypes honestly: distinguish working behavior, simulated transitions, and absent functionality. Never let a prototype's fake completion be recorded as a verified transaction.

Check access, device, audio if used, and recording arrangements. For mobile or physical tasks, preserve natural holding and input; capturing the screen alone may miss a gesture problem. Record only what is appropriate and needed, with consent and the actual retention/access rules. If recording is unavailable, notes can still support useful observation; state the limitation.

## HV-04 — Facilitate one person at a time

Use a calm, brief introduction in your own words. Example original wording:

> We are looking for places where this design makes your work harder. This is a review of the design, not your performance. Please tell me what you are noticing and trying to do. You can pause or stop. I may sometimes let you explore before I help so we can see what needs to be clearer.

Explain actual recording and privacy arrangements separately; never promise anonymity the setup cannot provide. Establish relevant background without turning the session into a long interview. Let the person examine the entry state and describe what they think it offers, then begin the tasks.

Ask for thoughts gently without demanding constant narration that changes the task. Neutral prompts include “What are you considering?” or “What did you expect there?” Avoid “Did you see the button?” or a question that reveals the desired route. Do not defend a design, praise an action as correct, or explain the model being tested. The facilitator's job is to understand the person's interpretation.

Let reasonable exploration occur. When someone is distressed, a safe limit is reached, or more struggle adds little insight, offer help or move on and record the intervention. A task completed after coaching is assisted, not independent success. After behavior has been observed, ask brief follow-up questions about expectations or meaning. Report preference statements separately from observed usability.

Close courteously. Note unresolved questions, but do not promise that requested features will be built. A focus group can explore attitudes; it is not a substitute for individual task observation.

## HV-05 — Make observation useful and respectful

Include relevant design, engineering, product, support, and decision-making colleagues as authorized observers. They watch without intervening or turning the session into employee evaluation. Share only approved information. Use a note format that separates evidence from interpretation:

| Task and participant code | Observed action/state | Participant explanation, if relevant | Assistance and outcome | Possible cause / next question |
|---|---|---|---|---|
| Actual observation only | What happened, where, and in what order | Brief paraphrase; no unnecessary personal details | Independent / assisted / not completed / stopped, with reason | Explicit inference |

Capture meaningful hesitation, first choices, mistaken models, workaround, recovery, and recurring effort. Record completion truthfully even if a person confidently reaches the wrong result. Note successful paths worth preserving. Do not label every pause a defect or infer a person's mental state from silence.

## HV-06 — Debrief promptly and choose changes

Hold a short debrief while observations are fresh, ideally the same day. Each observer identifies the serious task problems they saw; compare the actual evidence and agree on a small set the team can realistically address next. Missing representation and untested conditions stay visible.

Prioritize consequence, breadth of plausible impact, recurrence, recovery, and confidence. One severe error can outweigh many easy successes. A small sample does not provide a reliable population frequency estimate. A momentary self-corrected detour with no meaningful cost may not deserve a fix.

Prefer the smallest change that resolves the underlying difficulty. Consider better words, clearer grouping, a more predictable control, or removing competing content before adding features, explanation, or redesigning everything. Do not turn participant wish lists into requirements without examining the underlying need.

Assign an owner and concrete verification for each chosen change when those owners are known. Retest the changed task and check that an effective neighboring path was not broken. Preserve a short record of what was learned and what changed.

## HV-07 — Report a bounded conclusion

Use one or two pages for the decision summary where practical, with evidence/coverage in an appendix. Include dates, build/prototype, setting, recruitment fit, actual sample, task goals, assistance, meaningful outcomes, top findings, next changes, and limitations. Do not distribute full transcripts as the default deliverable.

Report small qualitative samples with counts and context, for example “two of three participants in this round needed help locating the relevant record.” Do not convert that into an asserted population rate. Timing may help compare repeated workflow burden; think-aloud timing is not equivalent to unmoderated production performance. Predetermine appropriate quantitative methods only when the question requires measurement at that level.

State what remains untested and what finding would change the next decision. A successful learning round is not a release approval, evidence of business demand, or proof of accessible completion for methods that were not tested.
<!-- END EMBED: audits/HUMAN-VALIDATION-PROTOCOL.md -->

---

## Embedded working material: `templates/UX-REVIEW-WORKSHEET.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Focused UX review worksheet

Use with `../audits/UX-INTUITIVENESS-AUDIT.md`, `../audits/HUMAN-VALIDATION-PROTOCOL.md`, and the shared contract. Fill only relevant rows; do not invent observations to complete a template.

## Scope

- Project/artifact and revision:
- Decision being informed:
- Primary role and required domain knowledge:
- Interface familiarity / return frequency:
- Method: heuristic inspection / actual participant observation / both:
- Environment, device, access method, and date:
- Participant sample and recruitment limits, if any:
- Capabilities or evidence unavailable:

## Task trace

| Task and intended outcome | Entry/context | First plausible action and why | Confusion, wrong turn, or repeated effort | Actual result and recovery | Evidence / finding ID |
|---|---|---|---|---|---|
| One real task per row | Include deep entry or interruption when relevant | Observation or explicitly labeled prediction | Separate necessary task thinking from interface burden | Record assistance and incomplete outcomes | Location or artifact |

For each meaningful choice: what must the person know, are the distinctions clear, and could a reasonable misunderstanding change the result? For each status: what cues show what happened and what remains to do?

## Coverage ledger

Use one row for each UX criterion UX-01 through UX-20. Group rows only when their applicability, assessment, evidence, and judgment are identical. Use the exact criterion IDs so omissions remain visible.

| Criterion ID(s) | Applicability and reason | Assessment | Evidence | Scoped quality / confidence | Finding or next verification |
|---|---|---|---|---|---|
| UX-01 | APPLIES / N/A / UNKNOWN | ASSESSED / PARTIALLY ASSESSED / NOT ASSESSED | Actual evidence | GREEN / YELLOW / RED, or no judgment | Stable ID or specific gap |

## Decision summary

- What works and should be preserved:
- Most consequential difficulty and affected task:
- Up to three changes for this round, with owner if known:
- Retest task and the result that would support the change:
- Other material findings retained for later:
- Conditional red flags, with relevance evidence and revisit trigger:
- Conclusion: HEURISTIC / OBSERVED, bounded to this scope:
- What this review cannot establish:

Use the report template for a combined review; do not duplicate this entire worksheet into a second report.
<!-- END EMBED: templates/UX-REVIEW-WORKSHEET.md -->

---

## Embedded working material: `audits/ACCESSIBILITY-INCLUSION-AUDIT.md`

> Complete working method/reference, with relative links adjusted for this dossier. This is original library material; apply relevant scope and do not count shared findings twice.

# Accessibility and inclusion in the actual task

Apply `../core/AUDIT-CONTRACT.md`. This is an evidence-based product review, not a certification. Map applicable current platform guidance and standards at audit time; do not infer legal compliance from automated checks.

## Tasks and conditions

Identify primary users, intended expertise, environments, devices, languages, input/output methods, and consequential tasks. Choose relevant combinations; do not require every assistive technology on every project.

| Area | Inspect directly | Evidence needed |
|---|---|---|
| Perception | Essential meaning survives text scaling, contrast changes, and non-color presentation | Rendered states and task observations |
| Navigation/input | Focus, semantics, keyboard, screen reader, alternative input, gestures | Completed task using the actual relevant method |
| Cognitive access | Labels, choices, memory burden, interruptions, error explanation | Representative task session and wrong-action recovery |
| Motion/audio | Reduction, mute, captions/transcripts, alternatives to essential sound or motion | Same outcome under altered presentation |
| Language/content | Localization, long text, writing direction where supported, plain language, cultural representation | Representative content and qualified language feedback when needed |
| Spatial/physical | Reach, seated/standing use, fatigue, field of view, occlusion and tracking loss | Device evidence under realistic conditions |
| Access constraints | Poor connection, older supported hardware, permissions, affordability or managed-device restrictions | Degraded-state task completion or honest limitations |

Source inspection and scanners can locate defects but cannot prove these tasks work. Missing device or participant access is NOT ASSESSED; record the smallest next verification needed. Don't stereotype capability by age or identity.

## Output

A task × access-condition matrix with PASS / FAIL / NOT ASSESSED / N/A, evidence, affected audience, severity, and recovery. Cross-reference existing findings. Identify critical exclusion, meaningful strengths, coverage limits, and the next test. Distinguish implemented affordances from observed success and from formal conformance claims.
<!-- END EMBED: audits/ACCESSIBILITY-INCLUSION-AUDIT.md -->

## Primary-source research receipt

**SK-R01 · consulted 2026-12-02.** Both pages of the author’s 2010 observer handout, including the participant-specific recording sheet. The earlier 13-chapter concordance has a separate provenance. [Instructions for Usability Test Observers](https://sensible.com/downloads/instructions-for-observers.pdf)

**Documented decision.** Krug gives each observer a job between sessions. Independently write down the three most serious difficulties for that participant while the events are fresh. At the debrief, decide which problems the team can repair during the coming month. Parking observer questions until the end protects the task from coaching.

**Great Minds worked application (fictional).** For a ticket exchange, two people reached checkout but missed that the original seat would be released. Preserve the rapid search and change the consequential choice. Ask each observer to cite an action, the consequence and any assistance. A vote for a prettier seat map lacks that evidence. Retest seat release with a fresh participant.

**Boundary and validation.** This handout establishes observer practice. It supplies neither prevalence estimates nor a pass threshold for safety-critical tasks.

### SK-R02 — publisher samples checked against the historical concordance

Inspected on 2026-12-02. New Riders’ third edition was published in December 2013. The public PDF is a 23-page sampler. Its chapter 4 occupies PDF pages 13–18 (one-based), corresponding to printed pages 42–47. The earlier 214-page file has different offsets. The preface and index in the sampler are separate from the book’s introduction. The online sample chapter and the PDF cover the same chapter. [Publisher’s edition and sample index](https://www.peachpit.com/store/dont-make-me-think-revisited-a-common-sense-approach-9780321965516)

| Source unit and fresh coverage | Decision supported and relation to inherited criteria |
|---|---|
| [Chapter 1, excerpt on unnecessary thinking](https://www.peachpit.com/articles/article.aspx?p=2209309) | Users must first decode an internal label or decide whether an item can be activated before they can pursue the goal. Inspect one doubtful label or target in context. Supports UX-01 and the intelligibility component of UX-04. |
| [Chapter 3, excerpt on visual hierarchy](https://www.peachpit.com/articles/article.aspx?p=2209310) | Importance, grouping and containment are different relationships. Enlarging a heading can increase its apparent importance while falsely placing an unrelated control within its scope. Check which items readers think belong together. Supports UX-02 and UX-05. |
| [Chapter 4, complete published sample](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf) | Understandable choices and continuing confidence matter more than counting transitions. A person with a home office may plausibly belong to two commercial segments. Before adding explanations, see whether the user’s goal permits a simpler first branch. For genuinely difficult choices put concise, noticeable help at the decision. Supports UX-06 and UX-11. |
| [Chapter 7, excerpt on taglines](https://www.peachpit.com/articles/article.aspx?p=2209312) | A line beside the site identity can establish what the organization offers. An appealing motto may leave a new visitor unable to describe the service. Krug credits Jakob Nielsen’s test of whether a competitor could use the same line. UX-10 applies when purpose or differentiation is genuinely unclear. |
| [Chapter 9, excerpt on testing early](https://www.peachpit.com/articles/article.aspx?p=2209313) | Ask someone unfamiliar with the work to try a task while the design can still change. Krug describes a short workshop test that exposes a maker’s blind spots. Supports UX-17 and the cadence decision in HV-01. The example cannot determine recruitment sufficiency for every task. |

**Additional transfer case.** A repair portal asks a home-based freelancer to choose “Business” or “Residential” before entering a serial number. Both categories fit. Prototype an initial serial-number lookup followed by a specific warranty question only when it matters. For an ambiguous warranty, put the deciding distinction alongside the choice and keep a way back. Observe whether a first-time customer chooses confidently, obtains the correct service path and can correct a mistake. Success on a single case would leave broader task and population coverage open.

**Remaining chapter boundaries.** Introduction and chapters 2, 5, 6, 8 and 10–13 remain inherited crosswalks in this pass. Chapters 1, 3, 7 and 9 have only the linked fresh excerpts. Chapter 4 was inspected in full. The 20 UX and seven HV items are the library’s operational adaptations. The separate observer handout corroborates parts of HV-05 and HV-06.
