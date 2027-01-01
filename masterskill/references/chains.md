# Skill chains

For tasks with two or more distinct steps. Adapted from [lazy-skills](https://github.com/fibrousop07-dev/lazy-skills) (MIT): names are mapped to skills in this library, and the chains marked (added) are new here.

Paths are relative to the library root; each means `<path>/SKILL.md`.

## Pipelines (in order)

| Task | Chain |
|---|---|
| New page or app | stack skill → `ui-ux-pro-max` or `design-taste-frontend` → `unslop` → `accessibility` → `performance` |
| Polish a built site | `impeccable` → `unslop` → `improve-animations` |
| Audit a site | `web-quality-audit` → only the failing areas: `accessibility`, `core-web-vitals`, `ecc/skills/seo`, `best-practices` |
| Animation on web | `ecc/skills/motion-foundations` → `ecc/skills/motion-patterns` → `improve-animations` |
| Animation on mobile | `animate-expo` |
| Ship | `best-practices` → `seo` → `core-web-vitals` → the host's deploy skill (`deploy-to-vercel` for Vercel) |
| Before launch (added) | `production-ready` → `launch-hardening` → `website-legal-checklist` if it serves India |
| Security audit | `security-audit` → `launch-hardening` for the fixes |
| Generic-looking site | `nine-design-moves` → `accessibility` → `performance` |
| 32-point production pass | `production-32` → `security-audit` |
| Backend feature (added) | `ecc/skills/api-design` → `ecc/skills/backend-patterns` → `ecc/skills/security-review` |
| Database change (added) | `ecc/skills/postgres-patterns` → `ecc/skills/database-migrations` |

Stack skills: React `vercel-react-best-practices`; React Native `vercel-react-native-skills`; other stacks, search the catalog.

## What connects to what

| After | Consider | Because |
|---|---|---|
| `ui-ux-pro-max` | `impeccable` | A chosen palette and style still needs a critique pass |
| `impeccable` | `accessibility` | Polish can break contrast and focus order |
| `impeccable` | `ecc/skills/motion-patterns` | Only if the polish pass calls for animation |
| `unslop` | `ui-ux-pro-max` | Removing generic styling needs a replacement palette and fonts |
| `web-quality-audit` | the failing specialist | The audit shows which one is needed |
| `ecc/skills/react-testing` | `ecc/skills/e2e-testing`, `webapp-testing` | Unit tests do not cover user flows |

## Rules

- Single-step task: skip this file.
- Load at most three skills, each only when its step starts. In a longer chain, pick the three that matter for this task.
- One animation library per project: keep what `package.json` already uses, even if a skill prefers another.
- A missing skill is not an error: carry on and say which one was missing.
- Add a chain only after actually using those skills together on a task.
