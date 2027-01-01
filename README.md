# Skill library: 815 Claude Code skills that pick themselves

Stop memorising skill names. `masterskill` searches the library before a task, loads the best match, and chains skills when a job has several steps. Skills stay out of your context until they are needed.

## What's inside

- **[masterskill](masterskill/SKILL.md)**: finds and chains skills for you
- **[launch-hardening](launch-hardening/SKILL.md)**: 200 security and legal checks for AI-built apps
- **[production-ready](production-ready/SKILL.md)**: speed, loading UI, security, scale, reliability
- **[security-audit](security-audit/SKILL.md)**: evidence-based code security audit
- **[production-32](production-32/SKILL.md)** and **[nine-design-moves](nine-design-moves/SKILL.md)**: checklists from popular reels
- **[website-legal-checklist](website-legal-checklist/SKILL.md)**: pre-launch checks for sites serving India
- **[agy-agents](agy-agents/SKILL.md)**: hand large tasks to parallel Antigravity agents to save Claude usage
- Design, frontend, animation and web quality skills, plus Everything Claude Code in [ecc/](ecc/)

Full list: [CATALOG.md](CATALOG.md). Sources: [INDEX.md](INDEX.md).

## Install

From your project folder:

```bash
git clone https://github.com/reythegreat07/claude-skill-library skills-library
mkdir -p .claude/skills
cp -r skills-library/masterskill .claude/skills/
```

Then add this line to your project's `CLAUDE.md`:

> Before starting a task, use the `masterskill` skill.

## Read before using

- Most skills were written by other people and have not been reviewed line by line. Read a skill and its scripts before running them.
- `agy-agents` runs agents with `--dangerously-skip-permissions`: they can change or delete files without asking.
- The legal checklists are not legal advice.

## Credits and licences

Thanks to the authors listed in [INDEX.md](INDEX.md). Their work keeps their own licences: see `_licenses/`, `ecc/LICENSE` and licence files inside skill folders. Most are MIT or Apache 2.0; Trail of Bits skills are CC BY-SA 4.0 and HashiCorp skills MPL 2.0; `unslop` by Damir Sokolovsky is CC BY 4.0. The Vercel skills are marked MIT in [their source README](https://github.com/vercel-labs/agent-skills). Folders were copied, and some renamed to their skill name.

If you are an author and want something removed, open an issue.
