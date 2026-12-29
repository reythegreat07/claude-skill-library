# Security checks (1-140)

Each line: what goes wrong → fix.

## Authentication
1. Passwords stored plain or with fast hashes → use the auth provider, or argon2id/bcrypt.
2. No login rate limit → limit per account and IP.
3. Login or reset reveals whether an email exists → same message and timing.
4. Weak password rules → minimum 8+ characters, block breached passwords.
5. Reset tokens reusable or long-lived → single use, short expiry, stored hashed.
6. OTP brute force → cap attempts, expire in minutes.
7. OTP or email sending can be spammed → per-number and global limits.
8. No email verification before trust → verify before granting access.
9. No MFA for admins → require it.
10. Default or seeded admin account left live → remove, force new credentials.
11. OAuth redirect URIs wildcarded → exact allowlist.
12. OAuth without state or PKCE → add both.
13. JWT signature, expiry, issuer or audience unchecked → verify all, pin the algorithm.
14. Long-lived tokens with no revocation → short access tokens, rotating refresh tokens.

## Sessions
15. Tokens in localStorage → HttpOnly cookies where the stack allows.
16. Cookies lack Secure, HttpOnly, SameSite → set them.
17. Session ID unchanged after login → regenerate.
18. Logout only clears the browser → invalidate on the server.
19. Password change keeps other sessions → revoke them.
20. No idle or absolute timeout → add, shorter for admins.

## Authorization
21. Changing an ID in a URL shows another user's record → ownership check per object.
22. Admin pages hidden only in the UI → enforce role on the server.
23. API accepts `role`, `isAdmin`, `price` or `userId` from the client → allowlist fields.
24. Row level security off → enable, deny by default.
25. Policies that allow any signed-in user everything → scope to owner or role.
26. Database service key used in browser code → server only.
27. Server actions or RPC functions without auth checks → check inside each one.
28. Database functions running with elevated rights to anyone → restrict execute.
29. Tenant ID taken from the request → derive from the session.
30. List, export and search endpoints skip filters → apply the same rules.
31. Removed staff keep access → revoke on role change.
32. GET requests change data → use POST, PUT, DELETE.

## Input and injection
33. Validation only in the browser → schema validation on the server.
34. SQL built by string concatenation → parameterised queries.
35. NoSQL operator injection → type-check inputs.
36. User HTML rendered raw (`dangerouslySetInnerHTML`, `innerHTML`) → escape or sanitise.
37. `javascript:` links from user input → allow http and https only.
38. Shell commands built from input → no shell, argument arrays.
39. `eval` or dynamic code on input → remove.
40. Server fetches user-supplied URLs → allowlist, block private and metadata addresses.
41. File paths built from input → resolve and confine to a base folder.
42. Open redirect parameters → relative paths or allowlist.
43. CSV exports execute formulas → prefix cells starting with = + - @.
44. Email header injection → reject newlines.
45. Prototype pollution from deep merges → block `__proto__`, validate keys.
46. No request body size limit → set one.
47. Regex that hangs on crafted input → simplify, cap input length.

## Browser protections
48. No Content-Security-Policy → add, without `unsafe-inline` where possible.
49. No HSTS → enable once HTTPS works everywhere.
50. Page can be framed → `frame-ancestors 'none'`.
51. No `X-Content-Type-Options: nosniff` → add.
52. Referrer leaks tokens in URLs → strict referrer policy, no tokens in URLs.
53. CORS reflects any origin with credentials → explicit allowlist.
54. Cookie-based requests without CSRF protection → SameSite plus CSRF token or origin check.
55. `postMessage` without origin check → verify origin.
56. Third-party scripts without review or integrity → remove, pin, or add SRI.
57. Private pages cached by browser or CDN → `Cache-Control: no-store`.

## Secrets and configuration
58. Keys in frontend bundle (including `NEXT_PUBLIC_` or `VITE_` variables) → server only.
59. `.env` committed or in git history → remove and rotate.
60. Secrets in logs or error messages → redact.
61. Same keys in dev and production → separate.
62. API keys with full rights → least privilege, domain or IP restrictions.
63. Debug mode or stack traces in production → disable.
64. Source maps publicly served → don't publish.
65. Test, seed or debug routes deployed → remove.
66. `.git`, backups or config files reachable over the web → block.
67. No secret scanning → add to CI and pre-commit.

## Rate limits, abuse and cost
68. API unlimited → rate limit.
69. AI or LLM endpoints open to anonymous users → auth plus quota.
70. No spending cap or billing alert → set both.
71. Signup spam → verification and bot protection.
72. Contact forms send unlimited mail → limit, honeypot or CAPTCHA.
73. Unbounded page size → cap.
74. Expensive search or report on demand → limit, queue, cache.
75. Retries without backoff → exponential backoff with a cap.
76. Recursive webhooks or functions → loop guard.
77. Coupons, referrals or trials farmable → one per verified identity, server enforced.

## File uploads
78. Any file type accepted → allowlist, check content not just extension.
79. No size or count limit → set.
80. Uploads served from the app's origin → separate domain, `Content-Disposition`.
81. SVG or HTML uploads run scripts → block or sanitise.
82. Public storage bucket → private, signed expiring URLs.
83. Original filenames used as paths → generate names.
84. Photo location metadata kept → strip EXIF.
85. No malware scan for shared files → scan.

## Data and database
86. N+1 queries → join or batch.
87. Missing indexes → index filtered columns.
88. No constraints → unique, foreign key, not-null, check.
89. Race conditions on balances, seats or stock → transactions, atomic updates.
90. Duplicate submits create duplicates → idempotency keys.
91. Database open to the internet → restrict network, require TLS.
92. App connects as superuser → limited role.
93. Connection exhaustion on serverless → pooler.
94. Sensitive fields returned by `select *` → return only needed fields.
95. Sensitive data unencrypted → encrypt at rest and in transit.
96. Cache keys without user ID → scope them.
97. Redis without auth or exposed → lock down.
98. Migrations run untested on production → staging first, reversible.

## Payments and webhooks
99. Price or total trusted from the client → compute on the server.
100. Order marked paid on browser redirect → confirm by verified webhook.
101. Webhook signature unchecked → verify with the raw body.
102. Webhook replays processed twice → store event IDs.
103. Negative or huge quantities accepted → bounds.
104. Currency or amount mismatch ignored → compare with the order.
105. Card data touching your server → use hosted fields or checkout.
106. Refunds or credits callable by users → admin only, logged.
107. Subscription access not removed on failure or cancel → handle those events.

## Dependencies and supply chain
108. Known vulnerable packages → audit and update.
109. No lockfile or floating versions → commit lockfile, `npm ci`.
110. Packages the AI invented or misspelled → verify name, owner, downloads.
111. Install scripts from unknown packages → review.
112. CI actions pinned to tags → pin to commit hashes.
113. CI secrets exposed to fork pull requests → restrict.
114. Unreviewed MCP servers, agent skills or hooks → read before enabling, least access.
115. No protection on the main branch → require review and checks.

## Logging, errors and monitoring
116. No error tracking → add.
117. No audit log of admin and data actions → add, tamper resistant.
118. Personal data, tokens or passwords logged → redact.
119. Failed logins and access denials unseen → log and alert.
120. No uptime or health check → add.
121. Errors swallowed silently → log and surface.
122. No security contact → publish `security.txt` or an email.

## Reliability and infrastructure
123. No automatic backups → daily, off-site, access controlled.
124. Restore never tested → test it.
125. No rollback path → keep previous release deployable.
126. No timeouts on outbound calls → set.
127. No graceful failure when a third party is down → fallback.
128. Long jobs in request handlers → queue.
129. Cloud accounts without MFA or shared logins → MFA, individual accounts.
130. Dangling DNS records → remove.
131. No SPF, DKIM, DMARC → add so your domain can't be spoofed.
132. Preview or staging public with real data → protect, use fake data.

## AI features
133. User text can override instructions → treat model output as untrusted.
134. Model can call destructive tools → allowlist, confirm, per-user permissions.
135. Retrieval returns other users' documents → filter by permission before retrieval.
136. Secrets or personal data placed in prompts → leave out.
137. Model output rendered as raw HTML or run as SQL → escape and validate.
138. No output token or loop limit → cap.
139. Users not told they are talking to AI → say so.
140. Health, legal or money advice with no limits → disclaimers and human escalation.
