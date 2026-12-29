# Skill library

A private collection of Claude skills. [CATALOG.md](CATALOG.md) lists every skill, [INDEX.md](INDEX.md) lists sources and cautions.

## Use it in a project

1. Clone this repo into the project as `skills-library/`.
2. Copy `skills-library/masterskill` into the project's `.claude/skills/`.
3. Add to the project's `CLAUDE.md`: "Before starting a task, use the `masterskill` skill."

After changing skills, run `python -I masterskill/scripts/catalog.py .` from this folder.

## Third-party content

Most skills were written by other people and keep their own licences (see `_licenses/`, `ecc/LICENSE` and files inside skill folders). Some sources publish no root licence, so keep this repo private unless you have checked each one. Skills have not been reviewed line by line.
