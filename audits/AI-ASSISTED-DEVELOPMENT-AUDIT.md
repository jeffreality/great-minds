# AI-Assisted Development Audit

> Apply `../core/AUDIT-CONTRACT.md` and the selected profile first. Examples are conditional; missing evidence is not N/A. Required outputs apply only to relevant, assessed areas.

## Purpose

This audit answers a different question from the normal launch audit:

> **If AI-assisted tools were used anywhere in this project, has the resulting work been reviewed, verified, cleaned, and made trustworthy enough to ship?**

This is not an AI-detection exercise and it is not an anti-AI checklist.

Do **not** attempt to estimate what percentage of the repository was written by AI. Do **not** infer authorship from style. Do **not** penalize a project because the audit assistant, Copilot, ChatGPT, Claude, Cursor, generators, templates, scaffolds, or code-generation tools were used.

The audit is concerned with the risks that AI-assisted development can introduce when output is accepted too quickly, incompletely reviewed, or allowed to make claims that have not been verified.

The standard is simple:

> **Could a competent human reviewer understand, defend, test, and maintain the shipping result regardless of how it was produced?**


> **v4 scope note:** This remains a quality/review audit of AI-assisted output. Do not use it as a proxy for UX quality, visual design quality, market demand, or business viability; those are evaluated by separate rubrics.

---

# 1. Rating System

Use the same GREEN / YELLOW / RED / N/A system as the launch audit.

## GREEN — Reviewed and trustworthy

Use GREEN when the available evidence shows that AI-assisted output has been treated as draft implementation rather than authority:

- critical behavior is verified by tests, build results, or direct implementation review,
- security-sensitive paths use appropriate established primitives and have proportionate scrutiny,
- generated/conversational residue has been removed from production paths,
- comments explain the code rather than the coding conversation,
- architecture is coherent rather than a pile of local generated solutions,
- dependencies and APIs are real, appropriate, and current enough for the release,
- user-facing claims match implemented behavior,
- public source looks intentionally maintained,
- and important limitations are stated honestly.

AI use can be extensive and still receive GREEN.

## YELLOW — AI-related review debt

Use YELLOW when the product may be shippable but there is evidence that AI-assisted work has not been fully normalized or independently verified.

Examples:

- conversational comments or prompt residue remain,
- TODO/FIXME notes express unresolved uncertainty in non-critical paths,
- duplicated or inconsistent abstractions suggest local generation without architectural consolidation,
- generated documentation is stale or overly confident,
- important behavior is only tested through happy paths,
- dependency choices are unexplained or weakly verified,
- comments restate obvious code instead of explaining intent,
- a public repository contains visible scaffold/sample residue,
- or a sensitive feature has not received the depth of review appropriate to its consequence.

## RED — AI-assisted development creates launch risk

Use RED only for concrete risk, not suspicion.

Examples:

- unresolved uncertainty remains in money, authentication, key handling, destructive actions, privacy, health, identity, or other high-consequence paths,
- security-critical code implements custom cryptography or authentication without strong justification and verification,
- code calls nonexistent, outdated, or misused APIs in a critical path,
- tests merely mirror the implementation and fail to exercise consequential failure cases,
- generated fallback behavior silently fabricates data or success,
- secrets or production credentials were exposed,
- user-facing security/privacy claims cannot be substantiated,
- dependencies are fabricated, abandoned, compromised, or materially unsuitable,
- or the team cannot reasonably explain or verify how a consequential feature works.

---

# 2. Evidence Rules

Prefer direct evidence over stylistic inference.

Useful evidence includes:

1. source implementation,
2. tests and test results,
3. build/lint/type-check output,
4. dependency manifests and lockfiles,
5. git history where useful,
6. `AGENTS.md`, repository AI instructions, or documented development workflow,
7. security/privacy documentation,
8. comments/TODO/FIXME/HACK markers,
9. generated files or scaffold metadata,
10. public README / setup instructions / website / store copy.

Do not call something "AI-generated" unless there is explicit evidence or the project owner states it. Otherwise describe the observable issue without speculating about origin.

Bad:

> This looks AI-generated and therefore risky.

Good:

> `PaymentService.swift:118-141` contains a conversational comment expressing uncertainty about retry behavior, and the retry path has no failure-state test.

---

# 3. Establish AI-Assistance Context

Determine, when evidence exists:

- which AI-assisted tools or code-generation systems are used,
- whether repository instructions exist for those tools,
- whether AI is used for implementation, tests, documentation, design, copy, migrations, scripts, or all of the above,
- whether there are declared areas requiring manual review,
- whether the project is Standard, Sensitive, or High-consequence,
- and whether the expected review depth matches that trust tier.

If the extent of AI use cannot be established, say **UNKNOWN**. Do not guess.

The audit still proceeds by examining the output.

---

# 4. AI Audit Lenses

## 4.1 Human Ownership & Explainability

Question:

> Could a competent maintainer explain and defend the consequential implementation choices?

Check:

- important algorithms and state transitions are understandable,
- security-sensitive behavior is not a mysterious generated black box,
- comments explain intent, constraints, or non-obvious decisions,
- critical invariants are visible in tests or documentation,
- unusual implementation choices have an identifiable reason,
- generated complexity has been simplified where appropriate,
- and there is no sign that compilation was treated as proof of correctness.

Do not require every line to have a human-authored design document.

For High-consequence products, unresolved "I think this works" behavior in critical paths is unacceptable.

---

## 4.2 Conversational / Prompt Residue

Search production-relevant source and docs for evidence such as:

- `if you want...`
- `you may want to...`
- `I'm not sure...`
- `depending on what you want...`
- `as requested...`
- `here's a version...`
- `the user asked...`
- `we can change this later...`
- `TODO` / `FIXME` / `HACK`
- placeholder prose,
- prompt fragments,
- model self-reference,
- explanations aimed at the project owner rather than future maintainers,
- generated demo/sample names left in production,
- commented-out alternate solutions from iterative prompting.

Do not mechanically flag every TODO or explanatory comment. Judge whether it communicates useful engineering intent or merely preserves the coding conversation.

Record exact file/line evidence.

---

## 4.3 Hallucination & API Reality Check

AI tools can confidently invent APIs, configuration keys, framework behavior, edge-case guarantees, or product capabilities.

For consequential code, verify as practical:

- referenced APIs actually exist,
- signatures and platform availability are correct,
- deprecated behavior is not relied on accidentally,
- framework semantics match assumptions,
- error behavior is understood,
- external service limits and status handling are not invented,
- configuration names match the real platform/library,
- and documentation claims are traceable to implementation.

Use builds, type checks, tests, local documentation, package metadata, and source inspection before assuming correctness.

Do not require live calls to production services.

---

## 4.4 Architecture Coherence

Look for generation-by-accretion problems:

- multiple competing abstractions for the same task,
- duplicated helpers with slight differences,
- bypassing central state/data/security layers,
- inconsistent naming or error models,
- unnecessary wrappers,
- dead experiments still reachable,
- giant files/functions produced without decomposition,
- excessive abstraction with no product benefit,
- copy-pasted validation logic,
- magic constants repeated across generated paths,
- features implemented differently in neighboring modules without reason.

The question is not whether the architecture is fashionable.

The question is whether it is coherent enough to maintain and safe enough to extend.

---

## 4.5 Security-Critical AI Review

Apply this section proportionately to the trust tier.

For Sensitive and especially High-consequence products inspect as applicable:

- key generation,
- key storage,
- signing,
- authentication,
- authorization,
- encryption,
- transaction creation,
- payment calculation,
- fee calculation,
- destructive actions,
- account recovery,
- remote requests,
- input validation,
- URL/deep-link handling,
- secret/config handling,
- local sensitive-data persistence,
- logging of private data,
- dependency trust,
- error/fallback behavior.

Ask:

- Are established libraries/platform primitives used where appropriate?
- Is custom cryptography/security code avoided unless genuinely necessary?
- Are failure cases tested?
- Can malformed, missing, stale, offline, rate-limited, or unauthorized responses create false success or fabricated values?
- Are secrets excluded from public source without making clean-room setup impossible to understand?
- Does any generated comment reveal unresolved uncertainty in a security-sensitive path?
- Does the product claim more security assurance than it has earned?

**Independent audit rule:** lack of a paid third-party audit is not automatically RED. For High-consequence products, note whether independent review is appropriate before meaningful scale and whether its absence is disclosed honestly.

---

## 4.6 Test Quality vs Generated Confidence

AI can generate large test counts that still provide weak assurance.

Inspect whether tests:

- cover consequential user behavior rather than merely getters/setters,
- include negative and malformed-input cases,
- exercise failure/retry/recovery behavior,
- test boundaries and invariants,
- cover persistence/migrations where relevant,
- test financial calculations and precision where relevant,
- avoid simply reproducing the production algorithm inside the test,
- verify public behavior rather than implementation trivia,
- and fail meaningfully when critical behavior is broken.

Do not award confidence based on test count alone.

For critical paths, identify important cases that remain UNVERIFIED.

---

## 4.7 Dependency & Supply-Chain Sanity

Inspect as applicable:

- package manifests,
- lockfiles,
- dependency pinning strategy,
- package provenance,
- duplicate libraries doing the same job,
- abandoned/unmaintained dependencies,
- suspicious packages with near-match names,
- unnecessary dependency expansion,
- license compatibility where material,
- and security-sensitive functionality delegated to appropriate libraries.

AI tools can suggest plausible but inappropriate or nonexistent packages. Verify consequential dependencies rather than trusting their names.

Do not demand zero dependencies.

---

## 4.8 Generated Documentation & Claims

Review README, security docs, privacy docs, support content, website copy, store copy, and inline documentation for:

- capabilities that do not exist,
- outdated architecture descriptions,
- generic claims not supported by implementation,
- overconfident security language,
- fake precision,
- invented metrics,
- stale screenshots or setup steps,
- contradictory terminology,
- excessive generic prose that obscures the actual product,
- and documentation that appears complete but fails a clean-room setup test.

Do not penalize polished prose because it may have been AI-assisted.

Judge truthfulness and usefulness.

---

## 4.9 UI / Website "Vibecoded" Reality Check

Do **not** rate aesthetics based on whether a reviewer says something "looks AI-generated" or "looks vibecoded." Those labels are subjective and unreliable.

Instead inspect concrete quality signals:

- hierarchy,
- spacing,
- responsiveness,
- accessibility,
- visual consistency,
- platform conventions,
- working navigation,
- loading/error/empty states,
- placeholder components,
- generic template copy,
- irrelevant decorative sections,
- duplicated components,
- inconsistent branding,
- trust-sensitive content,
- and whether the page clearly communicates the product.

If the site is aesthetically ordinary but coherent and functional, that is not an AI defect.

If it looks unfinished because actual placeholder/scaffold/generated residue remains, record that evidence.

---

## 4.10 Public Repository Reviewability

For publicly inspectable or open-source projects ask:

- Can an outside developer understand the architecture at a useful level?
- Is setup possible with documented replacement credentials/configuration?
- Are private secrets intentionally excluded?
- Are example configuration files safe?
- Does the README make clear what is and is not included?
- Are contribution/license boundaries understandable?
- Do comments read like maintainable source rather than an AI transcript?
- Are there unexplained generated files or artifacts committed unnecessarily?
- Does the repository contain enough evidence to distinguish "not configured for you" from "does not work"?

**Important:** production backend projects, API keys, `.env` secrets, signing identities, private databases, and service credentials should generally **not** be committed merely to make a public repository run out of the box.

---

# 5. AI Exposure Classification

In addition to GREEN/YELLOW/RED, report an **AI Review Exposure** level. This is not a quality score and does not measure how much AI was used.

## LOW

AI-assisted mistakes would have limited consequence and ordinary launch verification is sufficient.

Examples: static marketing site, non-destructive prototype, decorative copy.

## MODERATE

AI-assisted mistakes could meaningfully damage user experience, data integrity, purchases, privacy, or maintainability.

Examples: production consumer app, persistence layer, account system, paid unlocks.

## HIGH

AI-assisted mistakes could cause material financial, security, identity, health, child-safety, destructive, or irreversible harm.

Examples: wallets, signing keys, financial transactions, medical decisions, destructive security functions.

A HIGH exposure project can still receive GREEN. It simply requires stronger evidence.

---

# 6. Required AI Audit Output

The launch report must contain a dedicated **AI-Assisted Development Audit** section with:

1. **AI use evidence** — Known / Partial / Unknown, with sources.
2. **AI Review Exposure** — Low / Moderate / High, with reason.
3. **Overall AI audit rating** — GREEN / YELLOW / RED / N/A.
4. **Confidence** — High / Medium / Low.
5. **What looks well-reviewed** — concrete strengths.
6. **Conversational / generated residue** — exact findings, or "none found in inspected paths."
7. **Critical-path verification** — what was actually tested/reasoned through.
8. **Security-sensitive review** — for Sensitive / High-consequence products.
9. **Architecture coherence findings**.
10. **Dependency / API sanity findings**.
11. **Documentation / public-claim findings**.
12. **Unverified AI-related assumptions**.
13. **Required cleanup before launch**, if any.
14. **Recommended independent review**, if proportionate.

Also include a compact table:

| Finding | Evidence | Consequence | Rating | Action |
|---|---|---|---|---|
| | | | | |

---

# 7. Required Search Pass

Use repository-appropriate search tools to look for likely residue and uncertainty markers. Examples:

```text
TODO
FIXME
HACK
XXX
if you want
you may want
not sure
I'm not sure
as requested
depending on what you want
we can change
placeholder
sample data
mock data
example only
```

Also inspect:

- unusually broad exception swallowing,
- fallback values in consequential calculations,
- force unwrap/assert patterns where relevant,
- disabled lint/test rules,
- commented-out code in critical paths,
- duplicate security/payment helpers,
- unexplained custom cryptography,
- and dependencies introduced for very small tasks.

Do not treat keyword matches as defects automatically. Review context.

---

# 8. Final Standard

The presence of AI assistance is not the risk.

The risk is **unearned confidence**.

A launch-ready AI-assisted project should demonstrate that consequential output has been:

- understood,
- challenged,
- tested,
- cleaned,
- documented,
- and reviewed in proportion to what can go wrong.

The audit should make that evidence visible.

# Configuration classification

Classify credentials and configuration by actual capability and provider rules. Public project IDs or client configuration are not automatically secrets; private keys, privileged tokens, passwords, and signing material are. Do not claim that hiding a public identifier secures a backend. Inspect authorization and data-access controls. Never request production secrets merely to improve audit reproducibility.
