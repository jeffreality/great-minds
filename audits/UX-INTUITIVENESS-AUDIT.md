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
