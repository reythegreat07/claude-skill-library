---
name: security-audit
description: Run an evidence-based security audit of a web or mobile app's code (secrets, access control, injection, passwords, cookies, rate limits, dependencies, uploads, payments, headers) and report findings by severity. Use when asked for a security audit, security review, or whether an app is safe to launch.
---

# Security audit

Audit first, change nothing until the owner approves. Only audit the owner's own code. No attack or load testing against production or third parties. Never print a secret's value: give the file and line.

## 1. Map
List the stack, hosting, auth, database, payments, file storage, AI calls, and every way in: pages, API routes, server actions, RPC functions, webhooks, cron jobs. Name the personal data held and who may see it.

## 2. Sweep
Use Grep over source, excluding dependencies and build output. A hit is a lead to read, not a finding.

| Look for | Pattern to start from |
|---|---|
| Secrets in code | `sk_live_|sk-ant-|AKIA[0-9A-Z]{16}|AIza|service_role|PRIVATE KEY` |
| Secrets exposed to browsers | `(NEXT_PUBLIC|VITE|EXPO_PUBLIC)_\w*(SECRET|SERVICE|PRIVATE)` |
| Raw HTML | `dangerouslySetInnerHTML|innerHTML|v-html` |
| SQL built from strings | `(query|execute|raw)\s*\(\s*` followed by interpolation |
| Dynamic execution | `eval\(|new Function|child_process|exec\(` |
| Open CORS | `Access-Control-Allow-Origin.*\*|origin:\s*true` |
| Tokens in storage | `localStorage\.setItem\(.*(token|jwt|session)` |

Also check `git log -p` for committed `.env` files, and run the package manager's audit command (ask before installing anything).

## 3. The six from the launch reel
- Passwords hashed with Argon2id (or handled by the auth provider).
- API keys only on the server.
- Role-based access control enforced on the server.
- No SQL injection: parameterised queries everywhere.
- Rate limiting on login, OTP, public and paid endpoints.
- Cookies are Secure, HttpOnly and SameSite.

## 4. Trace access
For every entry point answer: who can call it, how is that checked on the server, and can caller A reach caller B's record by changing an ID? Check database row level security or rules. This is where the worst bugs are, and pattern search misses them.

## 5. Full checklist
Go through checks 1-140 in `launch-hardening/references/security.md` in this library. Mark each PASS, FAIL, N/A or UNVERIFIED with evidence.

## 6. Report
Per finding: severity, file and line, how it could be abused in one or two sentences, the fix. Order: Critical, High, Medium, Low. Then list what could not be checked (dashboards, DNS, cloud settings). Never call the app "secure": say what was checked.
