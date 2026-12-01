# Use Great Minds

Clone this repository and point your assistant to its RUN.md file. Choose the artifact, the decision under review, and the applicable profiles. For a host that accepts local Agent Skills, use this checkout as the jbb-great-minds skill directory. Host-specific activation has not been qualified.

Python 3 runs the optional CLI offline without dependencies. From the repository root, run:

```sh
python3 scripts/jbb.py route 'review the onboarding UX'
python3 scripts/jbb.py packet --team ux
python3 scripts/jbb.py validate
```
