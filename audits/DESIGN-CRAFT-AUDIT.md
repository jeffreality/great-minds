# Design Craft / Production Quality Audit

> Apply `../core/AUDIT-CONTRACT.md` and the selected profile first. Examples are conditional; missing evidence is not N/A. Required outputs apply only to relevant, assessed areas.

## Core question

> **Is this merely functional and competent, or does it look and feel like the work of an exceptional design team?**

This audit judges the quality of the actual execution: visual design, interaction design, motion, sound, language, detail, coherence, and finish.

It is separate from `CREATIVE-MARKET-FIT-AUDIT.md`, which asks whether the creative signals attract the right audience.

---

# 1. Rendered-artifact rule

Do not award strong design ratings from source code alone.

Inspect actual output whenever possible:

- screenshots at representative device/window sizes;
- live/runnable build;
- screen recordings;
- animations and transitions;
- sound/haptics;
- dark/light/high-contrast states;
- empty/loading/error states;
- store/marketing screenshots;
- icon/logo/illustration/3D assets.

If rendered output cannot be inspected, lower confidence and explicitly state the limitation.

---

# 2. Three quality bars

Evaluate against three separate bars:

### Shipping quality
Would a reasonable customer regard this as professionally finished?

### Portfolio quality
Would an excellent design studio willingly show this work as evidence of its craft?

### Award-contender quality
Is there enough originality, coherence, detail, and product-specific expression to plausibly stand beside recognized best-in-class work?

Do not call something award-worthy merely because it is attractive.

---

# 3. Design-system coherence

Audit:

- typography system;
- type hierarchy;
- spacing rhythm;
- layout grid;
- alignment;
- corner/radius language;
- borders/dividers;
- iconography;
- component consistency;
- control sizing;
- color roles;
- elevation/depth;
- imagery treatment;
- motion rules;
- sound/haptic vocabulary;
- content/copy tone.

Flag local one-off decisions that make the product feel assembled instead of designed.

---

# 4. Composition and hierarchy

For each major screen/state ask:

- What is the eye drawn to first?
- Is that the right thing?
- Is there a clear second and third level?
- Is negative space doing useful work?
- Are important objects visually related?
- Is density appropriate to the task?
- Does the screen still work when content is unusually short/long/empty?

Identify screens whose composition collapses under realistic data.

---

# 5. Typography

Assess:

- typeface appropriateness;
- hierarchy;
- measure/line length;
- leading;
- weight discipline;
- numeric/tabular handling;
- truncation/wrapping;
- capitalization;
- localization resilience;
- dynamic type/resizing behavior;
- optical balance.

Typography should be judged as part of the visual system, not merely for legibility.

---

# 6. Color and contrast

Assess:

- palette coherence;
- semantic color roles;
- contrast;
- gain/loss/error/success states;
- light/dark appearance;
- overuse of accent color;
- effects that impair clarity, consistency, performance, or intended character;
- whether color is carrying information alone;
- whether imagery and UI palette coexist.

---

# 7. Iconography, imagery, illustration, and 3D

Ask:

- Does asset quality match the rest of the product?
- Are icons from a coherent visual family?
- Are custom assets meaningfully better than platform defaults?
- Do illustration/3D styles have a recognizable point of view?
- Are stock, placeholder, AI-generic, or inconsistent assets visible?
- Is resolution/compression appropriate?
- Do hero visuals survive close inspection?

One visibly weak hero asset can lower perceived quality of the whole product.

---

# 8. Motion

Inspect actual motion where applicable:

- transitions;
- navigation;
- object continuity;
- loading/progress;
- success/failure;
- spatial movement;
- spring/physics behavior;
- reduced-motion behavior.

Ask:

- Does motion explain state and causality?
- Does it reinforce product personality?
- Is timing consistent?
- Is any motion decorative noise?
- Does the product feel alive without feeling busy?

---

# 9. Sound and haptics

If present, evaluate as a designed system rather than isolated effects.

Check:

- sonic identity;
- action confirmation;
- error/warning distinction;
- repetition fatigue;
- mix/level consistency;
- spatial placement where applicable;
- haptic correspondence;
- mute/silent/accessibility behavior;
- licensing/provenance separately under legal/IP.

Ask whether the sound could plausibly be recognized as belonging to this product.

---

# 10. Microcopy and language craft

Evaluate:

- button verbs;
- labels;
- empty states;
- onboarding language;
- permission explanations;
- errors;
- purchase copy;
- celebratory moments;
- settings descriptions;
- tone consistency.

Good microcopy should feel authored, concise, and specific to the product rather than generated boilerplate.

---

# 11. State completeness

Inspect the design quality of:

- first run;
- normal populated state;
- empty state;
- loading;
- stale/offline;
- permission denied;
- error;
- partial success;
- destructive confirmation;
- purchase pending/cancelled/restored;
- completion/success;
- unusually large/small data;
- accessibility/resized content.

A product is not polished if only the ideal screenshot is polished.

---

# 12. Platform expression

Ask two questions at once:

1. Does this feel appropriately native to its platform?
2. Does it have a product-specific identity beyond stock platform components?

Flag both extremes:

- unnecessary custom UI that fights platform behavior;
- generic component assembly with no authored point of view.

---

# 13. Distinctiveness / ownability

Explicitly answer:

- Is there a visual idea someone can recognize from across the room?
- Is there a signature interaction?
- Is there a recognizable motion language?
- Is there a recognizable sound/haptic moment?
- Would cropped screenshots still look like this product?
- What parts could be swapped with a competitor without anyone noticing?

For identity-led products, assess whether a distinctive expression improves the experience. A shared enterprise design system or a conventional utility can be excellent without unique controls or branding.

---

# 14. Weakest-screen test

Find up to five weak meaningful screens/components/states.

For each, explain:

- what lowers perceived quality;
- whether it is structural or cosmetic;
- whether it visually breaks the design system;
- whether it should be refined, rebuilt, or removed.

Also identify up to five strong ones and explain what should be protected.

---

# 15. “Agency portfolio” critique

Answer as if a high-end product/design studio were preparing the project for a case study:

- What would they remove before photographing it?
- What would they redo?
- What detail would they obsess over?
- What would they feature as the central design idea?
- Where is the project still explaining rather than demonstrating quality?

Do not imitate a particular living designer or studio style.

---

# 16. Generic / unreviewed design risk

Without speculating about authorship, inspect for recognizable low-effort patterns:

- gratuitous glass/blur;
- default gradient-on-black tech aesthetic;
- unrelated rounded cards everywhere;
- oversized generic marketing copy;
- emoji-as-iconography;
- inconsistent generated illustration styles;
- excessive decorative glows;
- template section rhythm;
- random animation;
- placeholder testimonials/metrics;
- visually impressive but semantically meaningless charts/diagrams.

Judge the observable outcome only.

---

# 17. Design kill criteria

RED may be appropriate when:

- visual hierarchy repeatedly obscures the core job;
- production assets look unfinished or inconsistent;
- key states are visibly broken;
- custom interaction quality is below platform-standard equivalents;
- a supposed premium product visibly feels cheap/template-driven;
- the design creates a material trust problem;
- the weakest screens undermine the product's claimed quality tier.

---

# 18. Required output

Produce:

1. Overall design verdict: GREEN / YELLOW / RED.
2. Shipping-quality score: 0–10.
3. Portfolio-quality score: 0–10.
4. Award-contender craft score: 0–10, without assuming award eligibility.
5. Up to 5 strongest design decisions.
6. Up to 5 weakest design decisions.
7. Weakest-screen/component list.
8. Distinctive/ownable design elements.
9. Generic/interchangeable elements.
10. Motion assessment.
11. Sound/haptic assessment or N/A.
12. State-completeness assessment.
13. Exact things that should NOT change.
14. Ranked refinements: critical / high-value / optional.
15. Evidence confidence and what rendered artifacts were actually inspected.

# 19. Design for the purpose of each surface

Before scoring craft, record a short design assessment: intended audience, job, frequency of use, first thing to notice, desired character, conventions to retain, and evidence of success. This is a local assessment of the actual surface, not a new universal house style.

| Surface | Prioritize | Evidence and stress checks |
|---|---|---|
| First impression: landing page, campaign, portfolio | Clear proposition, meaningful distinction, visual idea, proof and coherent next action | Cold entry, actual content, narrow viewport, loading and the promise-to-product connection |
| Repeated work: form, dashboard, table, settings | Orientation, task efficiency, useful density, state clarity and recovery | Realistic long labels, large/empty data, sorting/filtering, validation, interrupted work, permission denied, keyboard/focus and text enlargement |
| Narrative, expressive or spatial experience | Intended emotional sequence, meaning, discovery and viewpoint | Real sequence and relevant access conditions; preserve clear essential controls and exits |

Classify components individually on mixed surfaces. A polished campaign does not prove a usable form, and a frequent-use tool need not be a promotional spectacle. A meaningful expressive choice can be correct; evaluate its actual consequence.

For working interfaces, inspect available width and height after persistent navigation, headers and controls. Identify how much usable space remains for the task and what happens when content grows. Use measured viewports and actual platform/accessibility requirements, not a universal pixel quota or forced card count. Check overflow, truncation, wrapping, scrolling and focus visibility under realistic data and enlarged text. Do not make decorative framing consume the space needed for the core work.

Reuse findings from earlier craft, usability and access sections. Add to the report: surface classification, strongest intentional choice, actual task-space constraint, missing state evidence, and the smallest useful comparison. Distinguish an attractive screenshot from demonstrated workflow quality.
