# Great Minds

In the very first issue of Grant Morrison's *The Invisibles*, King Mob performs a magical ritual to summon John Lennon. His reasoning is that Lennon, through his music, ideas, influence, and place in our collective consciousness, has acquired many of the attributes of a god. So why not use the same ceremonial techniques traditionally used to summon gods and ask Lennon for advice?

I've always been fascinated by that idea.

Morrison has described this kind of invocation as summoning a state of mind, a state of consciousness. What interests me is the possibility of accessing a way of thinking that is fundamentally different from your own.

What if we could use AI to do something similar?

Not to recreate a person or pretend to have a conversation with the dead, but to draw upon the accumulated knowledge of how someone sees the world, approaches problems, makes decisions, and creates things. Their philosophies, experiences, instincts, methods, contradictions, and even the things they instinctively reject.

Imagine taking something you've been working on and handing it to Jim Henson, Steve Jobs, Hayao Miyazaki, or Richard Feynman. Each might hold it up to the light a little differently, turn it around, and notice something that you — or the others — hadn't seen.

And what happens when you bring several of those minds together? What might a filmmaker notice about a piece of software? What might a physicist contribute to a work of fiction? What might a fictional character reveal about a very real problem?

That's what I want Great Minds to explore.

Great Minds is an open-source, continuously evolving library of perspectives that can be summoned individually or brought together to explore an idea, challenge an assumption, review a project, or influence the direction of something you're creating.

The intention isn't to surrender your judgment to these minds. It's to expand your own.

Our approach to collaboration is called **Good, and…**, inspired by the improvisational principle of *yes, and*. We recognize what's already working, contribute something new, and explore where that combination might take us. Sometimes that means challenging a decision. Sometimes it means recognizing that something is already wonderful and shouldn't be changed.

The library currently contains 164 standalone persona dossiers, 43 teams, and 18 audit methods. But those numbers aren't particularly important. What matters is the depth of understanding we can accumulate about each mind and the possibilities that emerge when their perspectives intersect.

Every new book, interview, experiment, documented decision, or personal contribution is an opportunity to deepen that understanding. Anyone can contribute a perspective, including their own. You don't need to be famous to have a valuable way of thinking.

My hope is that Great Minds becomes something people return to throughout the creative process, not simply when they're looking for feedback, but whenever they're curious about what they might be missing.

**Not just a collection of great minds, but a continuously growing collection of what made those minds great.**

## Get started

Open the [offline visual library](docs/index.html) from a local checkout to find perspectives and assemble a team. Choose a [task workflow](workflows/PLAYBOOKS.md) and a [collaboration mode](modes/GOOD-AND.md), or start with a runner below.

Give your assistant access to the Great Minds checkout and the material you want it to work with. Ask it to read the relevant runner below. Include the artifact or project path, its audience and stage, any constraints, and the decision you want help making. You can request specific perspectives from the [roster](personas/ROSTER.md), or let the runner choose a panel. For installation and local skill setup, see [the installation guide](setup/INSTALL.md). The skill name is `great-minds`.

| What you want to do | Start here | What to supply and what to expect |
|---|---|---|
| Get a focused review, brainstorm, or compare options | [RUN.md](RUN.md) | Share the artifact or idea and your question. Expect a small panel, strengths to preserve, improvements, material concerns, and ways to verify the next step. Use this for tasks such as onboarding, pricing, or product naming. |
| Audit a project or release | [RUN-PROJECT-AUDIT.md](RUN-PROJECT-AUDIT.md) | Supply the project, revision or milestone, and the decision under review. The runner screens all [audit methods](core/AUDIT-MANIFEST.md), applies those relevant to the project, and records findings, coverage, and the limits of the evidence. A focused audit reports its partial scope. |
| Run a formal creative critique | [RUN-CREATIVE-CRITIQUE.md](RUN-CREATIVE-CRITIQUE.md) | Supply the current artifact, brief, intended effect, and creative constraints. Expect specific strengths, craft issues, concrete alternatives, and comparisons that could resolve disagreements. Use it as the creative section of a broader audit when applicable. |
| Add a persona or deepen an existing one | [RUN-ADD-PERSONA.md](RUN-ADD-PERSONA.md) | Supply the person or character, source materials, research scope, and intended edition. Expect a standalone dossier, source coverage, calibration cases, and a research receipt. |

For example, ask “Read `great-minds/RUN.md` and review the onboarding in this prototype. Focus on where a first-time user might hesitate, preserve what already works, and propose one usability test.”

### Add or deepen a persona

Ask a browsing-capable assistant **“Add [name] to Great Minds”**, with an affiliation if it helps identify the person. The [research runner](RUN-ADD-PERSONA.md) covers discovery, source acquisition, dossier writing and voice analysis. To start or resume the private research record yourself, run:

```sh
great-minds "Teddy Park" --context "YG Entertainment and THEBLACKLABEL"
great-minds --help
```

1. Fill in the research assignment in [RUN-ADD-PERSONA.md](RUN-ADD-PERSONA.md). Name the person or character and canon, identify the sources, specify whether to include external primary-source research, and choose an internal, private, or public contribution draft.
2. Follow the [research protocol](templates/GREAT-MINDS-PERSONA-RESEARCH-PROTOCOL.md), [persona template](templates/PERSONA-TEMPLATE.md), and [schema](schemas/persona.schema.json). Check the roster first and keep the existing slug when extending a dossier. Record exactly what you inspected, distinguish documented ideas from original adaptations, and include worked examples, counterexamples, and calibration results.
3. For a contribution, prepare the dossier and research receipt, then place the persona in `personas/<stable-slug>.md`. Keep working notes and private sources in the ignored `research/` directory or outside the checkout. Only publish cleared references. Update source and principle records as needed. Change team routing only if the new perspective adds something to that panel.
4. After integrating the dossier, run the commands below from the repository root to rebuild the index and roster, validate the library, and run the tests. Try the relevant search and packet commands to confirm the persona can be found and loaded. See [contributor checks](CODEX.md).

```sh
python3 scripts/gm.py reindex
python3 scripts/gm.py validate
python3 -m unittest discover -s tests
```

### Browse the library or assemble a review packet

The optional Python CLI works offline. From the repository root, try these commands.

```sh
python3 scripts/gm.py list
python3 scripts/gm.py search "Steve Krug"
python3 scripts/gm.py search --artifact game
python3 scripts/gm.py route "review the onboarding UX"
python3 scripts/gm.py packet --team ux --include april-dunford > review-packet.md
python3 scripts/gm.py packet --personas jim-henson,susan-kare
python3 scripts/gm.py packet --personas steve-krug --voice steve-krug
```

Use [team IDs](teams/index.json) with `--team` and persona slugs with `--include` or `--exclude`. The packet contains the selected dossiers and working guidance. When two dossiers embed the same method, the second points to the complete copy earlier in the packet. Give it to your assistant with the artifact and your question, or work through it by hand.

When you want help with phrasing, add `--voice` and the slug of a selected persona with a [voice guide](voices/README.md). The CLI adds the guide to the packet. Default reviews use your assistant’s ordinary writing style.

For an experience that should make an ordinary thing worth exploring, try [Childlike Wonder](workflows/PLAYBOOKS.md#childlike-wonder). It keeps six permanent members and uses your brief to select three for the packet.

```sh
python3 scripts/gm.py packet --team childlike-wonder --brief "Help a visitor make a prediction and discover how a familiar object works"
```

## Try a review

Suppose you are deciding whether to offer lifetime access to a service with recurring data costs. Open the Warren Buffett profile below, give your reviewer the pricing proposal and cost assumptions, and ask which assumption would change the decision. For a negotiation with the provider, add the William Ury profile and compare alternatives.

For logos, wordmarks and visual identity systems, use [Visual Identity Creation](workflows/PLAYBOOKS.md#visual-identity-creation) with the [Visual Identity Masters](teams/ROUTING.md#visual-identity-masters). The packet includes [Visual Pleasure](techniques/VISUAL-PLEASURE.md), a [credited reference gallery](reference/VISUAL-IDENTITY-GALLERY.md) and [AI-assisted design tool notes](workflows/VISUAL-DESIGN-TOOLS.md). Try `python3 scripts/gm.py packet --team visual-identity-masters --brief "refine a wordmark and typographic identity"`.

When deciding where to spend limited time across products you own, use [The Rainmakers](workflows/PLAYBOOKS.md#the-rainmakers). Bring an inventory of products, evidence of paid demand, and a time budget. The panel compares opportunities and defines what a small test would need to show before you invest more. Try `python3 scripts/gm.py packet --team rainmakers --brief "allocate 100 hours across owned products and test willingness to pay"`.

For other reviews, choose from the [complete roster](personas/ROSTER.md) or the selection below and supply the artifact, the decision you face, and any constraints. Use the [Good, and… review method](modes/GOOD-AND.md) to identify a strength worth preserving, an improvement supported by the artifact, and a test that could change your conclusion. You can do this by hand or with your preferred AI assistant.

| Topic | Profile |
|---|---|
| Negotiation | [Chris Voss](personas/chris-voss.md) |
| Negotiation | [William Ury](personas/william-ury.md) |
| Finance and accounting | [Warren Buffett](personas/warren-buffett.md) |
| Finance and accounting | [Charlie Munger](personas/charlie-munger.md) |
| Data and analytics | [Andrew Ng](personas/andrew-ng.md) |
| Data and analytics | [Cathy O'Neil](personas/cathy-oneil.md) |
| Operations | [Tim Cook](personas/tim-cook.md) |
| Operations | [Akio Toyoda](personas/akio-toyoda.md) |
| People and culture | [Satya Nadella](personas/satya-nadella.md) |
| Marketing and sales | [Estée Lauder](personas/estee-lauder.md) |
| Marketing and sales | [Oprah Winfrey](personas/oprah-winfrey.md) |
| Customer experience | [Tony Hsieh](personas/tony-hsieh.md) |
| Customer experience | [Sonia Cheng](personas/sonia-cheng.md) |
| Technology | [Jensen Huang](personas/jensen-huang.md) |

## Repository map

The root runners above are the entry points. [SKILL.md](SKILL.md) lets compatible assistants discover the skill, and [AGENTS.md](AGENTS.md) and [CODEX.md](CODEX.md) give contributors the same checklist. [CODEX-RUN-LAUNCH-AUDIT.md](CODEX-RUN-LAUNCH-AUDIT.md) keeps older prompts working by forwarding them to the project audit. [LICENSE](LICENSE) covers the public project and [.gitignore](.gitignore) helps keep local work, caches, audit artifacts, and private records out of ordinary Git staging.

| Directory | What it contains and why it exists |
|---|---|
| [`personas/`](personas/) | The full named dossiers provide the reasoning, methods, examples, and limits used in reviews. The [roster](personas/ROSTER.md) is for browsing and the [authoring notes](personas/README.md) explain how to maintain dossiers. |
| [`voices/`](voices/) | Optional [writing and delivery guides](voices/README.md) for selected personas. |
| [`docs/`](docs/) | Offline catalog and generated browser data. Open [the visual library](docs/index.html) directly from disk. |
| [`catalog/`](catalog/) | The generated [persona index](catalog/index.json) lets the CLI and assistants find profiles by name, ID, and domain before loading the selected dossiers. It also records file hashes for validation. |
| [`teams/`](teams/) | [Routing guidance](teams/ROUTING.md) explains how to choose complementary perspectives. The [team index](teams/index.json) supplies panel IDs, keywords, default members, and method lists for the CLI. |
| [`audits/`](audits/) | The [audit manifest](core/AUDIT-MANIFEST.md) indexes all 18 methods, from usability and accessibility to market fit, operations, award readiness, and evidence validation. Each method specifies what to examine and how to judge it. |
| [`core/`](core/) | The [contract](core/AUDIT-CONTRACT.md) governs evidence and ratings, [continuity](core/AUDIT-CONTINUITY.md) preserves decisions across revisions, and the [quality check](core/AUDIT-QUALITY-CHECK.md) checks the report before handoff and records common failures and recovery. The [manifest](core/AUDIT-MANIFEST.md), [depth contract](core/PROFILE-DEPTH.md), and [source ingestion rules](core/SOURCE-INGESTION.md) guide method selection and library maintenance. |
| [`modes/`](modes/) | [Good, and…](modes/GOOD-AND.md) sets the default stance for constructive collaboration. Preserve what works, build on it, and address material problems. |
| [`workflows/`](workflows/) | The [constructive review workflow](workflows/CONSTRUCTIVE-REVIEW.md) sequences a review from scope through recommendations. The [naming playbook](workflows/NAMING-PLAYBOOK.md) applies a repeatable process to naming options. |
| [`techniques/`](techniques/) | Reusable practices for adopting existing solutions, using project context, checking craft, handling evidence and dissent, preserving strengths, and designing for delight. A panel can use them across different audits. |
| [`templates/`](templates/) | Starting points for briefs, reports, scorecards, and worksheets. State, decision, and evidence templates help resume audits. The organization pack captures local standards, while the persona, principle, and research templates keep new library material traceable. |
| [`reference/`](reference/) | Source ledgers, coverage maps, and the [principle map](reference/PERSONALITY-PRINCIPLE-MAP.md) trace ideas to the research behind them. [Calibration cases](reference/AUDIT-CALIBRATION-CASES.md) help evaluate reviewers. [Public evidence](reference/evidence/) records source coverage, worked comparisons and [upstream provenance](reference/evidence/UPSTREAM-SOURCES.md). |
| [`schemas/`](schemas/) | The [persona](schemas/persona.schema.json) and [voice](schemas/voice.schema.json) schemas define the fields checked by the CLI. |
| [`scripts/`](scripts/) | [`gm.py`](scripts/gm.py) handles search, routing, packet assembly, indexing, and validation. |
| [`tests/`](tests/) | [CLI tests](tests/test_gm.py) check catalog integrity, routing, packet contents, required material, and compatibility. |
| [`setup/`](setup/) | The [installation guide](setup/INSTALL.md) explains how to use the checkout as a local skill or run the CLI directly. |
| [`upstream/`](upstream/) | Third-party license notices preserve the attribution and license terms for upstream material used in the library. |

Audit reports and continuity records belong to the project being reviewed. See [where audit records go](core/AUDIT-CONTINUITY.md).

## Standing on the shoulders of others

Great Minds began as a personal collection of perspectives and review methods for making creative and technical work better. As the collection grew, we discovered that other open-source communities were already exploring many of the same ideas. Rather than reinvent everything or compete with them, we looked for opportunities to learn from their work, incorporate useful ideas, and build on what already existed.

Several projects have helped shape Great Minds:

- [AI Boardroom](https://github.com/evoputa/ai-advisory-board) — a collection of named advisors spanning business and professional disciplines. Eight of its topic files, from [this verified revision](https://github.com/evoputa/ai-advisory-board/tree/8b950a5bcb091ee0954e4f5cb54635c5c88f4311), served as research inputs for the 14 profiles in the table above.
- [The Agency (Agency Agents)](https://github.com/msitarzewski/agency-agents) — a collection of specialist agents and practical working methods. Its Whimsy Injector inspired our purposeful delight technique.
- [Agents of AI](https://github.com/MShneur/Agents-of-AI) — an inspiration for separating perspectives from techniques, workflows, modes, and teams, and for capturing distinctive vocabulary and recurring objections in persona metadata.

Great Minds has its own emphasis: deeply researched, self-contained profiles of identifiable people and characters; constructive collaboration; evidence-based reviews; and preserving what works as a project evolves. We welcome contributions that deepen the research, improve the methods, introduce new perspectives, or help these libraries work together. Where a contribution would also benefit another project, we encourage sharing it back upstream.

## Sources and license

Public personas are research-informed editorial interpretations of published work and other publicly available information. Practitioners may also contribute their own perspectives. Each dossier records its sources, distinguishes documented ideas from our interpretations and adaptations, and identifies the limits of the research. The use of a person's name does not imply their participation in a review or endorsement of the project.

Great Minds is released under the [MIT License](LICENSE), consistent with the permissive licensing of the upstream material incorporated into the project. We retain the original [AI Boardroom MIT notice](upstream/AI-BOARDROOM-LICENSE.txt) and [Agency Agents MIT notice](upstream/AGENCY-AGENTS-LICENSE.txt), along with attribution for the material that informed our work.

The project's license covers the project material subject to the applicable license terms. External books, articles, interviews, and other referenced works retain their own rights and terms.
