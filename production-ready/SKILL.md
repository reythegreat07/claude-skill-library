---
name: production-ready
description: Pre-launch audit for an app that works on localhost but is not yet production ready, covering speed, loading UI, security, scale and reliability. Use before deploying or launching, or when asked "is this production ready".
---

# Production ready

Source: the five areas shown in an Instagram reel by @code.xverse. The reel's own prompts are sent by DM and are not reproduced here: the instructions below were written for this skill.

## How to work

1. Read the stack and hosting first. Many hosted platforms already provide caching, load balancing, rollback or backups.
2. Audit all five areas and report each check as pass, fail or not applicable, with the file or setting that shows it. Say what you could not check.
3. Rank failures by the harm they would cause, then ask which to fix. Do not add paid services or infrastructure without the owner's approval.

## 1. Speed
- Find N+1 queries: a query inside a loop, or one request per list item. Batch or join them.
- Check indexes on filtered and sorted columns, and paginate long lists.
- Cache data that is read often and changes rarely (the reel suggests Redis). Add it only where measurement shows a need, and define when entries expire.

## 2. UI
- No blank screens while loading: show skeleton loaders shaped like the content.
- Every data view also needs an empty state and an error state with a retry.

## 3. Security
- No secret keys in browser code, the built bundle or git history. Calls that need a secret go through the server. A key that was exposed must be replaced.
- Rate limit public and paid endpoints (the reel's example: 100 requests per minute) and return 429.
- Check that the server, not just the UI, enforces who can read and change each record.

## 4. Scale
- Move slow work (email, reports, image processing) to a queue.
- Keep servers stateless so more than one instance can run behind a load balancer.

## 5. Reliability
- Daily database backups, and a restore that has actually been tried.
- A way to roll back a bad deploy, automatic where the platform supports it, including what happens to database migrations.
