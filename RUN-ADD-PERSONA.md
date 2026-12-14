# Great Minds — Create or Deepen a Persona

Follow the [persona research protocol](templates/GREAT-MINDS-PERSONA-RESEARCH-PROTOCOL.md) together with the current persona schema, source-ingestion rules, depth contract and evidence requirements.

## Start with a name

A name is enough to begin. Use any supplied role, organization, language, or work to confirm identity. Default to external primary-source research for a name-only request. Ask about identity only if the available evidence leaves multiple plausible people.

```sh
great-minds "Person Name" --context "Affiliation or known work"
```

The CLI preserves a resumable intake in `private/research/<slug>/INTAKE.md` with an Open Library lookup and search links. See `great-minds add --help` for intake flags. A browsing-capable assistant carries out the rest of this runner. Treat the initial search results as leads. Search in the subject's original language where relevant, prioritize firsthand interviews, talks, essays, credited work and books, and verify attribution before making claims.

### Collect books and other source materials

Use the exact title, author, and edition to find a copy through the publisher, library, or an authorized source. After a browser download, import the file with `media --file`. For a direct download, use `media --url`.

```sh
great-minds media person-name --url "$BOOK_DOWNLOAD_URL" --filename "Book Title.epub"
great-minds media person-name --file "$BOOK_FILE"
```

The command queues PDF, EPUB, MOBI, AZW3 or DjVu books in `private/media/todo/<slug>/`. You can also place books, transcripts or recordings there directly. The media tree is Git-ignored. Record edition, pages or chapters inspected, access and relevant gaps in the source ledger. Keep full copies, private notes, and download credentials in the private workspace.

### Track research passes

```sh
great-minds processing status --person person-name --model "GPT-6.2-Sol medium fast"
great-minds processing complete 'private/media/todo/person-name/Book Title.epub' \
  --model "GPT-6.2-Sol medium fast" --coverage "Edition, chapters and other material inspected" \
  --output personas/person-name.md
great-minds processing requeue 'private/media/person-name/Book Title.epub' --model "Astra medium"
```

Use the requested model in the research host. The CLI manages the queue and receipts. When the dossier and research receipt are ready, record the completed pass and list each deliverable with `--output`. The command stores the source SHA-256, model label, coverage, date and output hashes in the private ledger and moves the source to `private/media/<slug>/`. Add `--verified-model` when the host confirms the model and preset. Requeueing preserves prior passes. For earlier books with no file-specific receipt, status reports `unrecorded`; a model attribution on a dossier alone does not establish that a particular ebook was inspected.

Pass a source filename to `great-minds processing status` to check just that file. Use the path under todo while it is queued and the path under the person's media directory after completion.

Record the model label and its attribution in the dossier's `processing` header. Use `assumed` for a retrospective or user-supplied label and `verified` when the runtime confirms it. Apply the same header to a voice reference only when that pass produces or materially updates it.

## Research assignment

**Person:** [PERSON'S NAME]

**Source materials:** [BOOKS, DOCUMENTS, FILES, INTERVIEWS, URLS OR DIRECTORIES]

**Additional research:** [SUPPLIED SOURCES ONLY / INCLUDE EXTERNAL PRIMARY-SOURCE RESEARCH]

**Edition:** [INTERNAL / PRIVATE / PUBLIC CONTRIBUTION CANDIDATE]

## Instructions

Determine whether this person already exists in Great Minds. If so, enrich their existing canonical persona rather than replacing it or creating a duplicate.

Examine all accessible supplied materials systematically. Work through every chapter, section or document, retaining a source-coverage ledger.

Extract the person's distinctive worldview, philosophy, reasoning, instincts, taste, terminology, allergies, creative methods, decision-making, experiences, contradictions, exceptions and standards of excellence.

Convert this knowledge into detailed, practical guidance that another AI can apply to projects the person has never encountered.

Preserve the complete relevant working knowledge in one self-contained Markdown persona file. Do not impose a word limit or reduce substantial research to a short summary.

Separate documented philosophy from interpretation and original Great Minds adaptations. Preserve precise source references, collaborators, research limitations and attribution.

Include operational methods, diagnostic questions, creation templates, review templates, worked examples, counterexamples, validation methods and complementary perspectives.

Categorize the persona using the existing Great Minds taxonomy and metadata conventions. Include editorial archetypes, observable work strengths, lexicon, allergies and explicit activation criteria.

Calibrate the persona against neighboring perspectives and a strong generic AI review. Determine what distinctive value it contributes.

Preserve all previously accumulated knowledge. Document any necessary corrections rather than silently deleting earlier research.

## Deliverables

1. A comprehensive canonical persona Markdown file.
2. Complete source and chapter coverage records embedded within the dossier.
3. Calibration cases and results, distinguishing actual tests from proposed tests.
4. A research receipt identifying what was studied, what was learned and what remains missing.
5. Catalog and routing updates, if integration is authorized.
6. A [voice reference](voices/README.md) when substantial, directly attributed writing or speech supports repeatable patterns. Use the same slug, distinguish edited or translated speech from original language, and report which registers the corpus supports. With sparse material, record the gap in the receipt and defer the voice file.

Verify the exact repository boundary before modifying any repository files. Preserve private and public editions separately.

Proceed autonomously through all accessible research. Do not stop because an individual source is unavailable; record the gap and continue.

Do not publish, commit, push or submit external contributions without my explicit approval.

The objective is to capture this person's distinctive judgment as comprehensively as the available evidence permits — not to produce a book report.

For a public contribution, use a current dossier and the live schema for the discovery fields. Record disciplines, artifacts, activities, thinking approaches, capabilities with reasons and limits, and relationships with other minds. Set maturity using the cumulative criteria in the [taxonomy](catalog/taxonomy.json) and point to supporting evidence in the dossier. Rebuild discovery data with the canonical CLI and verify the new dossier in both a packet and the offline catalog.
