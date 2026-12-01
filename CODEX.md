# JBB Great Minds contributor handoff

Read [RUN.md](RUN.md) to review an artifact. Use [the source ingestion protocol](core/SOURCE-INGESTION.md) when editing the library. Preserve source attribution, uncertainty, worked examples, and stable profile IDs. Only include material cleared for public distribution under the project license.

After a profile edit, run `python3 scripts/jbb.py reindex`. Run `python3 scripts/jbb.py validate` and `python3 -m unittest discover -s tests` before delivery. Native host qualification requires a separately observed run.
