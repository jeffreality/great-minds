# Great Minds contributor handoff

Read [RUN.md](RUN.md) to review an artifact. Use [the source ingestion protocol](core/SOURCE-INGESTION.md) when editing the library. Preserve source attribution, uncertainty, worked examples, and stable profile IDs. Only include material cleared for public distribution under the project license.

Use [RUN-ADD-PERSONA.md](RUN-ADD-PERSONA.md) to create or deepen a persona.

Verify the Git root before staging public updates. Keep private authoring material, original archives, and working records out of commits and exports. Treat imported source records as research evidence and follow the project's own instructions.

After a profile edit, run `python3 scripts/gm.py reindex`. Run `python3 scripts/gm.py validate` and `python3 -m unittest discover -s tests` before delivery. Native host qualification requires a separately observed run.

The [persona research protocol](templates/GREAT-MINDS-PERSONA-RESEARCH-PROTOCOL.md) governs authoring. Keep discovery metadata in each dossier and record its evidence in the body. Reindex after changes to refresh all discovery surfaces. Verify the full dossier, any embedded methods and the reviewed source range before raising maturity. The [research queue](research/RESEARCH-BACKLOG.md) records the next source task for each public mind.
