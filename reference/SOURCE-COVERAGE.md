# Source coverage and adaptation notes — v6

Prepared September 12, 2026. This records how supplied sources informed an original operational audit method. It is not a book reproduction, an author endorsement, a claim of official Southwest policy, or evidence that any project has passed a UX review.

## Sources actually reviewed

- Steve Krug, *Don't Make Me Think, Revisited: A Common Sense Approach to Web Usability*, supplied 214-page PDF. The attachment filename says 2013; the edition's copyright page says 2014. Reviewed the introduction and all 13 substantive chapters, including their examples and practical testing guidance. Selected figures were inspected visually to verify hierarchy, navigation, and facilitation examples.
- Ken Blanchard and Colleen Barrett, *Lead with LUV: A Different Way to Create Real Success*, supplied 175-page PDF, copyright 2011. Reviewed Herb Kelleher's foreword and the substantive dialogue through Final Words and Ken Blanchard's epilogue, including service, leadership, accountability, employee care, and culture examples. The operational-support diagram was also inspected visually.
- The previously supplied Dieter Rams text and [Vitsœ's account of the ten principles](https://www.vitsoe.com/us/about/good-design), checked during the preceding kit review. Retained as an optional design lens. The software tests and interpretation are this kit's adaptation.
- [Kiro steering documentation](https://kiro.dev/docs/steering/), checked during the preceding kit review on September 12, 2026, supports manual inclusion and file references. It does not establish the team's installed configuration or available tools.

Page references below identify the supplied editions: **PDF** is the one-based viewer page; **printed** is the number on the book page. These references help verify source grounding; the operational criteria are paraphrased applications, not claimed quotations. Copyrighted PDFs, extracted text, and page images are not distributed with this kit.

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

## Leadership and service: coverage of the supplied book

This book is a dialogue with examples and reflection prompts rather than the same 13-chapter structure. The table follows its substantive sections and separates direct authorship from reported experience.

| Source location | Foundation used | Operational coverage |
|---|---|---|
| Herb Kelleher's foreword, PDF 12–13; printed xi–xii | Durable care, dignity across status, generosity, and fairness that includes discipline | PF-05, PF-08, PF-10; shared attribution boundary |
| Opening leadership discussion, PDF 15–19; printed 2–6 | Leadership as influence and contribution beyond title | PF-01, PF-02, PF-06 |
| Success and recognition, PDF 20–25; printed 7–12 | Specific appreciation, candid correction, accountability and care together | PF-05, PF-06 |
| Mentors and formative influences, PDF 26–33; printed 13–20 | Respect, contribution, learning from others, complementary strengths; recollections involving Herb | PF-06, PF-07, PF-10 |
| Servant leadership, PDF 34–40; printed 21–27 | Direction and the responsibility to support people in achieving it | PF-01, PF-02, PF-03 |
| Employees, customers, and sustainable business, PDF 41–70; printed 28–57 | Employee enablement, thoughtful service, responsible resource use, and their proposed relationship | PF-02, PF-09; H-02, H-04, H-06, H-07 |
| Worker representation and community, PDF 71–74; printed 58–61 | Partnership and respect for people beyond the immediate transaction | PF-07, PF-10; H-08, H-09 |
| Vision, purpose, values, and examples, PDF 75–106; printed 62–93 | Clear purpose, prioritized values, internal service, accountability, employee protection, appropriate fun | PF-01, PF-04, PF-05, PF-10; H-09, H-10 |
| Strategic direction and operational support, PDF 107–116; printed 94–103 | Leaders enable those serving others; responsibility and responsiveness belong together | PF-02, PF-03, PF-11; H-05, H-06 |
| Discussion of love and its components, PDF 117–137; printed 104–124 | Patience, kindness, generosity, courtesy, humility, unselfishness, good temper, guilelessness, sincerity | PF-08's observable, inclusive process translations; H-07 through H-10 |
| Sustaining culture and proactive communication, PDF 138–143; printed 125–130 | Ongoing structures, participation, meaningful timely information, continuity | PF-07, PF-11; H-04, H-11, H-12 |
| Feedback, development, and support, PDF 144–146; printed 131–133 | Listen to difficult information, develop others, avoid bureaucracy that serves only the hierarchy | PF-02, PF-06, PF-07; H-12 |
| Final Words, PDF 147–156; printed 134–143 | Service over self-importance, stepping back for successors, human consequences of continuity and follow-through | PF-09, PF-11; H-05, H-06, H-11 |
| Ken Blanchard's epilogue, PDF 157–158; printed 144–145 | Apply service-oriented leadership within one's own sphere, not only as criticism of others | PF-01, PF-07, PF-08, PF-11 |

### Boundaries and translation choices

The book's workplace stories, financial results, leaders/titles, fare practices, employee arrangements, committees, and service examples describe a historical setting. They establish neither current company policy nor causal proof of the proposed management philosophy. No claimed current operational rule, benefit, staffing arrangement, response-time target, or financial result has been imported from them.

The hospitality audit turns care into observable service work: orientation, waiting, accurate expectations, continuity, authorized help, recovery, dignity, closure, and learning. It does not require a brand voice, humor, sentiment, or a particular emotional style. This is a synthesized application of the two supplied books, not a claim to have reviewed an additional hospitality textbook.

The leadership audit evaluates enabling systems and decisions, not minds or moral worth. Religious framing in the source is not prescribed as workplace belief. Personal sacrifice, physical affection, family identity, compulsory fun, or constant availability are not requirements. Kindness coexists with accountability and protection from abuse.

Historical stories about exceptional discretion are translated into **clearly authorized discretion and effective escalation**. They do not permit bypassing safety, identity, privacy, security, labor, or other applicable controls. Sensitive personal stories are not reproduced in the team package.

## Herb now; Nuts! later

The direct Herb-authored source available here is his two-page foreword. The body also includes Colleen's recollections and attributed anecdotes involving him; those remain secondary accounts. They can inform bounded questions about respect, listening, fairness, and employee support, but do not amount to a comprehensive independent Herb evaluation.

*Nuts!: Southwest Airlines' Crazy Recipe for Business and Personal Success* is by Kevin and Jackie Freiberg; it is about Southwest and its leadership, not a book authored by Herb. It was referenced in the supplied leadership book but has **not** been supplied or reviewed independently for this kit. No invented *Nuts!*-based audit is included.

When that source is available: read it; distinguish authors' interpretation from direct quotations/reported events; map new evidence to existing PF/H criteria; add only supported gaps; preserve historical-versus-current boundaries; and update this coverage table and README. Do not duplicate the same issue under multiple named evaluators.
