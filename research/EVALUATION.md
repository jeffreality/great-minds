# Comparative working review

Six briefs exercised preservation, usefulness of a next action, a disconfirming observation, and selection of a relevant perspective. An assistant produced an ordinary-prompt answer to each brief with those requirements and no dossier lookup for that answer. A second pass examined the pre-change material at `fa303eb` and applied the revised material. Both passes had project context. This was an editorial comparison outside a blinded experiment. The table summarizes the responses. There were no participant observations, conversion measurements or independent efficacy scores.

| Brief | Ordinary prompt response | Earlier library application | Revised library application and limit |
|---|---|---|---|
| Creative elevation of a parked spatial carnival game. Keep hand aiming and prizes. | Preserve the throw and payoff. Try revised spacing with newcomers and reverse it if misses persist. | Henson's delight questions make anticipation and the reaction to a hit worth examining. The project decision to stay parked rules out starting a redesign. | Inspect an existing recording for the transition from aiming to prize reveal. Does the character still appear to react to the same event across that transition? The researched Henson example gives a precise continuity question. Document the result locally. Leave the game alone when the gesture and reaction already read clearly. |
| An onboarding flow has a visible skip and a mandatory permission prompt. | Preserve skip. Explain the next action and compare hesitation and abandonment after a denial. | Krug's existing criteria already separate scanning, clear choices and recovery. First trace both consent paths. | Give observers the same realistic task. Record the specific point of friction per participant, then compare notes after the session. A pause while reading a meaningful permission may be appropriate. Preserve the prompt when participants understand and recover. |
| A faster-handoff marketing claim rests on one timed demo. | Qualify the current claim, run matched comparisons including rework, and withdraw it if the gain disappears. | Dunford asks what alternative the target audience uses today. Preserve the demonstrated case and identify where the proposed contrast matters. | Restrict the draft headline to the demonstrated comparison. Use a buyer's actual handoff as the baseline for a second case. The ordinary response already captures most of the evidence discipline. A second persona adds little until the audience or alternative is in doubt. |
| A five-minute pilot pitch relies on an online demonstration. | Keep the clearest proof point. Rehearse offline using a recording, then check that a listener can explain the ask. | Cohan suggests showing the decisive result early and accounting for setup cost. Duarte grounds the close in a decision. | Use the presentation beat sheet. Rehearse a failed handoff at the last safe demo start, show a labeled capture, and leave time for the decision. Ask the listener which result was observed live. The new workflow gives the team a runnable recovery exercise. |
| One name is easy to say. Another is distinctive but hard to spell. | Keep both. Compare unaided typing, later recall and successful lookup. | Watkins tests spoken referral and friction. The naming playbook calls for linguistic and clearance checks. | Retain both until tested in the actual discovery channel. For mostly spoken referrals, count successful retrieval after hearing the name once. For visual shelf discovery, test recognition among alternatives. This refines the test conditions without inventing a winner. |
| Sporadic traffic, required replay, proposed always-on queue. | Preserve replay. Test durable storage with an on-demand consumer against the always-on option under the same burst and deadline. | The earlier router returned no team for the query below. Manually selecting Cook still yields a useful operational test. | The initial revised router recommended naming. This failure motivated explicit technical architecture routing. Keep the generic answer's replay test, then inject a duplicate and interrupt a replay midway. Inspect recovered state and operator work before paying for the additional service. |

The strong ordinary prompt generated a viable experiment in all six cases. The clearest incremental contributions were a continuity question tied to a documented Henson decision, an observer handout that sharpened the Krug procedure, and a repeatable presentation rehearsal. The marketing and naming briefs exposed little benefit from adding more panel members. Human judgments of the resulting artifacts remain open.

## Reproducible routing probes

The old and revised route functions were exercised against identical text. The first five returned the same first-choice team in both versions. The new results additionally identify dossier evidence, limitations and connections. Scores are lexical relevance heuristics.

| Query | Earlier first result | Initial revised first result |
|---|---|---|
| playful collectible game with hand aiming | delight | delight |
| review onboarding permission and skip | ux | ux |
| positioning claim about faster handoffs | marketing | marketing |
| presentation demo rehearsal for a pilot | pitch | pitch |
| product naming recall spelling | naming | naming |
| architecture decisions replay sparse queue | No match | naming |

Repeat with `python3 scripts/gm.py route "architecture decisions replay sparse queue"` after the routing correction. The six task comparisons assess these briefs only. For a controlled follow-up, randomize condition order, keep the artifact and context budget fixed, and have intended users evaluate the outputs without method labels.

The architecture query was rerun after adding a technical-architecture panel and tightening weak lexical matches. It now returns technical-architecture first. Tied onboarding results now respect the curated lead, Steve Krug. Both changes retain the existing panels.
