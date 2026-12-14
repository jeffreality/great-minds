# Voice guides

A dossier helps decide what matters. A voice guide helps a writer express the finding. Each guide is an original editorial exercise. The person named in the dossier did not write the examples or review the artifact.

Try the same fictional brief with two guides. At a museum, a brass dial moves a neighborhood map between 1920 and today. A schoolyard now occupies the site of a creek. Visitors pass the display without turning the dial. Add a short invitation that leaves the discovery to them.

```sh
python3 scripts/gm.py packet --personas steve-krug --voice steve-krug
python3 scripts/gm.py packet --personas fred-rogers --voice fred-rogers
```

Give the packet and brief to a writing assistant. The CLI assembles the evidence and instructions. It does not run a model or synthesize audio. Omit `--voice` for the usual review. A named guide must belong to someone already on your panel. One guide shapes delivery at a time. Keep other panelists’ findings and disagreements intact. In the [offline catalog](../docs/index.html), include a person with a guide. Choose an optional writing guide in Your team before copying the prompt or exporting the selection.

## Contribute a guide

1. Start with a sibling guide. Match the filename `<slug>.md` and the `persona` field to an existing dossier. Use one JSON value per front matter line and follow the [schema](../schemas/voice.schema.json). Cite exact dossier headings in `sections`.
2. Describe rhythm, sentence choices, what to leave unsaid and when this approach fails. Give separate original examples for writing and speaking, with a delivery note and a counterexample. Label an interpretation of dossier material `dossier-adaptation`. A dossier written by an editor cannot establish a speaker’s cadence.
3. For `media-informed`, study attributable speech or writing across contexts. Keep private originals, speaker notes, timestamps and working drafts outside the public guide. Record the scope and limits in the dossier using only cleared descriptions. Distinguish prepared speech, spontaneous answers and other speakers. Test the guide against a held-out passage and a different subject.
4. Store drafts in ignored local research or as `<slug>.local.md`. The CLI skips those files. Publish only cleared, original guidance. Keep quotations, contact information, external links, recordings and transcripts out of guides. Never present a draft as testimony or endorsement. Human review is still required to assess rights and source fidelity.
5. Run the [contributor checks](../AGENTS.md). Compare a plain packet with one requested guide. Inspect the result for changed facts, invented memories and recognizable copied phrases. Keep the ordinary wording wherever it works better.

## Evidence standards

- Label a guide media-informed after inspecting substantial, directly attributed samples that support repeatable observations across independent sources. Seek more than one setting where possible. For a voice limited to a single register, explain the scope and use enough material within it to distinguish a pattern from a one-off. Sparse interviews, isolated quotations and collaborator paraphrases belong in the research receipt as leads.
- Identify the medium, audience, language, date, and what was actually inspected. Distinguish authored text, direct speech, edited quotations, translations, recollections by others, and co-authored work.
- Keep sample notes and precise locators in ignored research. Use original examples in shared files. Record observed vocabulary in context. Call a phrase recurring only when it recurs in the inspected corpus and say which sources support it.
- Describe style as observable choices. Connect each choice to a sample. Separate a choice from the subject matter, and from catchphrases supplied by interviewers or copied by a translator.
- Describe variation by register. When spoken audio is unavailable, limit claims to the edited text. Mark one-off observations, weak samples and open questions.
- Include original exercises labeled as such. For a useful check, use a new topic, compare the result to a plain baseline, and ask whether the structure survives removal of borrowed phrases. Never present generated text as the person's actual words.
