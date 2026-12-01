# Use Great Minds

Clone the repository with `git clone https://github.com/jeffreality/great-minds.git` and point your assistant to `great-minds/RUN.md`. Choose the artifact, the decision under review, and the applicable profiles. For a host that accepts local Agent Skills, use this checkout as the great-minds skill directory. Host-specific activation has not been qualified.

Python 3 runs the optional CLI offline without dependencies. From the repository root, run:

```sh
python3 scripts/gm.py route 'review the onboarding UX'
python3 scripts/gm.py packet --team ux
python3 scripts/gm.py validate
```
