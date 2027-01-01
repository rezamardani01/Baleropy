# Security guidance

- Keep tokens, webhook routes, payment data and raw updates out of logs. Framework error logs use exception classes in place of arbitrary exception messages. Inspect custom logging, proxy access logs and application error handlers separately.
- Serve webhooks over TLS with an unguessable route and a trusted verifier. Set aiohttp Application(client_max_size=262144) and a corresponding proxy limit when using max_payload_bytes=262144. Chunked bodies are buffered up to the application cap before the per-handler check. Apply a request timeout upstream. Reject excessive load and make business actions idempotent.
- Only use trusted ApiServer templates and proxies. File paths are relative and redirects are refused. Keep arbitrary URLs out of low-level stream_content calls. Restrict outbound access at the network layer. See [OWASP SSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).
- Choose an application-controlled local path. Set max_bytes for downloads, especially in memory. Caller-owned streams may contain partial results. A filesystem destination is replaced after success.
- Keep writes out of automatic retry loops. A timeout does not determine whether the service committed a write. Rate limits are local to the session. Account for all workers when selecting limits.
- Run pip-audit in the actual deployment environment and review pinned versions. A clean scan only covers advisories available to the scanner. No credential or live service is required by the offline suite.

Report suspected issues privately to the maintainer. Include a minimal sanitized reproduction and affected versions. Never paste production credentials into a public issue.
