# Use Great Minds

Clone the repository with `git clone https://github.com/jeffreality/great-minds.git` and point your assistant to `great-minds/RUN.md`. Choose the artifact, the decision under review, and the applicable profiles. For a host that accepts local Agent Skills, use this checkout as the great-minds skill directory. Host-specific activation has not been qualified.

Python 3 runs the optional CLI offline without dependencies. From the repository root, run:

```sh
python3 scripts/gm.py route 'review the onboarding UX'
python3 scripts/gm.py packet --team ux
python3 scripts/gm.py validate
```

For offline browsing, open `docs/index.html` directly from the checkout. Keep the adjacent CSS, JavaScript and generated data files together. Select a suggested team or assemble a custom panel, then copy the prompt or export the selection. The export includes a CLI command for that exact panel. A Markdown-only host can start with [the task workflows](../workflows/PLAYBOOKS.md) and [roster](../personas/ROSTER.md).
