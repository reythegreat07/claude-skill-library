---
name: production-32
description: The 32-point production checklist for an app: fast, good-looking, secure, scalable, reliable. Use when asked to make an app production ready or to apply the 32 prompts.
---

# Production in 32 points

Source: the 32 items shown in an Instagram reel by @buildbya.ditya. The names are the reel's; the notes were written here, not the creator's prompts.

Audit each against the code, report pass, fail or not applicable with evidence, then fix only what the owner approves. Skip what the app's size does not justify and say why.

## Fast
1. Redis caching: cache hot, rarely changing reads, keyed per user where private, with a TTL.
2. Debounce search: wait about 300 ms after typing and cancel stale requests.
3. Lazy-load images: below the fold only.
4. WebP photos: or AVIF, sized for the screen.
5. Paginate API: cap page size.
6. Fix N+1 queries: join or batch.
7. Brotli compression: usually a host setting.

## Looks good
8. Skeleton loaders: shaped like the content.
9. Optimistic UI: update at once, roll back and say so on failure.
10. No layout shifts: reserve space for images and late content.
11. Responsive layouts: check 375, 768 and 1280 px.
12. Empty states: say what goes here and offer the next action.
13. Page transitions: short, and off for reduced motion.

## Secure
14. Argon2id passwords (or the auth provider's hashing).
15. API keys on server.
16. RBAC, checked on the server.
17. No SQL injection.
18. Rate limiting, returning 429.
19. Secure cookies: Secure, HttpOnly, SameSite.

## Scalable
20. Horizontal scaling: more than one instance works.
21. Job queue for slow work such as video, PDF and email.
22. Stateless servers: no sessions or files on local disk.
23. Load balancing.
24. Circuit breakers on failing dependencies.
25. Idempotency keys so retries do not charge or create twice.

## Reliable
26. Automated backups, with a tested restore.
27. Structured logs without personal data or secrets.
28. OpenTelemetry traces and metrics.
29. API timeouts on every outbound call.
30. Integration tests on the main flows.
31. Auto rollbacks, or a one-step manual one.
32. Monitor p95 response time and alert on it.
