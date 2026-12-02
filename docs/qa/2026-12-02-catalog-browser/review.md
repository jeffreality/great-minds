# Catalog browser review · December 2, 2026

Opened the [catalog](../../index.html) directly from a checkout in headless Chromium 151.0.7922.34 with network access disabled. The page loaded its generated data file and displayed 146 public dossiers. The browser recorded zero HTTP requests and zero uncaught page errors.

| Task | Observed result |
| --- | --- |
| Find a person with a keyboard | Tab reached the skip link. Enter focused search. Typing “Steve Krug” placed his dossier first. Enter opened the filters, and selecting Include with Enter preserved focus on the pressed button. |
| Compare ranked filters | Selecting the UX and accessibility domains returned seven perspectives with Any and three with All. Results displayed their matching terms. A nonsense query returned zero results. Clear restored the catalog and Show more expanded the list to 24. |
| Read a source boundary | Opening Krug’s research coverage revealed its source scope. The full-dossier link resolved to an existing local file. |
| Find another angle | Including Krug surfaced Akio Toyoda with a reason tied to observing work. Try another changed the suggestion. |
| Assemble a panel | Excluding Krug before choosing the UX workflow produced Don Norman, Susan Kare and Dieter Rams. Searching “onboarding” suggested the UX panel. Trying to include a sixth person kept the five members and displayed an explanation. |
| Use the result elsewhere | The downloaded JSON contained the three included IDs, the explicit exclusion, workflow, question, review prompt and an executable packet command. The suggested team linked to its specific playbook section. A separate permission-granted browser context read Krug’s dossier path back from the clipboard after Copy. Simulating denied clipboard access selected the full prompt for manual copying. |
| Navigate a narrow viewport | At 390 × 844 and 320 × 844 the document fitted the viewport horizontally. The team navigation link moved focus to the builder. Choosing the design workflow at either width populated four names. |

[Desktop capture at 1280 × 900](desktop.png) · [Mobile viewport capture at 390 × 844](mobile.png)

## Design findings

These are editorial inspections using Great Minds dossiers. Browser interaction is automated. Human usability, screen-reader operation, physical touch, Safari and Firefox remain unassessed.

| Lens | Finding and decision |
| --- | --- |
| Steve Krug | On narrow layouts the team follows the results. Keep a visible team count and a persistent link that focuses the builder. Choosing a preset with an existing panel explicitly says it replaces the team. |
| Susan Kare | A book, pencil, chip, rising line, eye and stack distinguish broad subjects. Each symbol sits beside the person’s name and spelled-out domains. Buttons use visible verbs and programmatic pressed states. |
| Dieter Rams | Keep the first card focused on the invitation, strengths and team actions. A native disclosure holds source limits, skill rationale and related dossiers. |
| Edward Tufte | Show matched terms and the research maturity label with its underlying coverage. Stable subject colors retain their meaning as rows reorder. The number of matching perspectives is a count, independent of the maturity label. |
| Pum Lefebure | The serif title, small warm accent and ruled entries carry the publication’s identity to the compact view. Native controls keep the team builder recognizable. |

The next human check would ask a first-time reader to find two perspectives on an onboarding decision, exclude one suggested member and explain the source limits of a replacement using only the catalog.
