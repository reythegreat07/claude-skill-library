---
name: launch-hardening
description: Audit and fix the security and legal gaps AI-built apps commonly ship with (auth, access control, secrets, rate limiting, caching, uploads, payments, privacy, consent, consumer law). Use before launch, after large AI-generated changes, or when asked to harden, secure or legally check an app.
---

# Launch hardening

200 checks:
- [references/security.md](references/security.md): checks 1-140 (cyber security and abuse)
- [references/legal.md](references/legal.md): checks 141-200 (privacy and law, India first)

## Workflow

1. **Map the app.** Framework, hosting, database, auth provider, payment provider, third parties, what personal data is stored, who the users are (including anyone under 18), and which countries they are in.
2. **Audit.** Read both reference files. For each check record PASS, FAIL, N/A or UNVERIFIED with the file, line or setting as evidence. "Looks fine" is not evidence. Anything only visible in a dashboard you cannot open is UNVERIFIED.
3. **Report** failures first, ordered: Critical (data can be read or changed by the wrong person, money can be taken, a secret is exposed), High, Medium, Low.
4. **Fix** only what the owner approves, in that order, in small changes. Add a test that fails before the fix and passes after.
5. **Re-check** each fixed item and list what is still open.

## Rules

- Test only the owner's own app, locally or on staging. No load or attack testing against production or third parties.
- Never print secret values. Report where they are.
- Ask before anything that deletes data, rewrites git history, rotates keys, changes production settings or adds a paid service.
- Never invent company details or publish legal text as final. Legal items need a lawyer's review.

## Fix recipes

### Rate limiting
- Use a shared store (Redis or the platform's limiter). In-memory counters reset on restart and do not work across instances or serverless functions.
- Key by user ID when signed in, otherwise by IP taken from a trusted proxy header only.
- Starting points, to tune: login 5 per 15 minutes per account and IP; OTP or password reset 3 per hour; general API 100 per minute; paid or AI endpoints a per-user daily quota plus a global spending cap.
- Return 429 with `Retry-After`. Decide whether a limiter outage blocks or allows: block on auth and paid endpoints.

### Caching (Redis or platform cache)
- Measure first, and fix the query or index before caching it.
- Put the user or tenant ID in the key of anything private. A shared key leaks one user's data to another.
- Set a TTL on every key and delete the key when the data changes.
- Never cache responses with `Set-Cookie` or personal data in a public CDN.
- The app must still work when the cache is down. Redis must require auth and not be open to the internet.

### Access control
- Check on the server, for every record: who is asking, and may they touch this one.
- With Supabase or Firebase, turn on row level security or security rules and deny by default. Test with two accounts that user A cannot read or write user B's data.

### Secrets
- Move to server-side environment variables, rotate anything that was ever exposed, and add a secret scan to CI.
