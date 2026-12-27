# 10. Secure Configuration and Hardening Checklist

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

The checklist below translates the risk register's proportionate controls and Hardening IDs into actionable work items. The source CSV references H-01 through H-15 but does not provide their official names or descriptions. Therefore, the H-ID descriptions below are proposed mappings for this report and should be reviewed and approved by the project owner before being treated as the authoritative control catalogue.

| ID | Control | Recommended configuration / action | Threats | Suggested owner |
| --- | --- | --- | --- | --- |
| H-01 | Rate limiting and abuse controls | Apply per-IP and per-account limits to login, password reset, uploads and expensive search routes; monitor repeated failures. | T-01, T-09, T-10 | Platform / Ops + Backend Dev |
| H-02 | Stripe webhook verification and event handling | Verify the signature against the raw request body; reject stale timestamps; store event IDs and prevent duplicate processing. | T-02, T-06 | Backend Dev |
| H-03 | Secure session cookie settings | Set Secure, HttpOnly and appropriate SameSite attributes; use HTTPS and rotate/invalidate sessions safely. | T-08 | App Lead |
| H-04 | Administrator MFA and credential protection | Require MFA for administrator accounts; use a modern password-hashing algorithm with appropriate work factor; protect recovery flows. | T-01, T-08 | App Lead |
| H-05 | Server-side authorization and data ownership | Check authenticated identity, role and record ownership on every request; deny by default. | T-07, T-11, T-12 | Backend Dev / Platform Ops |
| H-06 | Parameterized database queries | Use parameterized queries or safe ORM methods; allowlist sortable/filterable column names. | T-03 | Backend Dev |
| H-07 | Invoice request schema and business validation | Use allowlisted DTOs; reject client-supplied protected fields; calculate amounts and payment state on the server. | T-04 | Backend Dev |
| H-08 | Private object storage and signed downloads | Disable public bucket access; use opaque object keys; authorize each download and issue short-lived pre-signed URLs. | T-07 | Platform / Ops |
| H-09 | Upload and request resource limits | Set maximum body/file size, allowlisted MIME types, file signature checks, timeouts and resource limits. | T-09 | Platform / Ops |
| H-10 | Admin route role guard | Attach server-side admin authorization middleware to every privileged API route; test direct API calls. | T-12 | App Lead |
| H-11 | Authentication and reset-flow abuse protection | Use per-email cooldowns, IP throttling, generic responses and monitoring for suspicious login/reset activity. | T-01, T-10 | Backend Dev |
| H-12 | Audit and webhook event records | Record actor, action, target, timestamp, request context and outcome; protect records from alteration; persist webhook receipts. | T-02, T-05, T-06 | Platform / Ops + Backend Dev |
| H-13 | Object-level authorization tests | Test that one client cannot view, update, download or delete another client's invoices, notes or files. | T-11 | Backend Dev / QA |
| H-14 | Safe errors and security headers | Return generic production errors; keep stack traces server-side; apply a suitable Content Security Policy and other security headers. | T-08 | App Lead |
| H-15 | Authorization coverage review | Maintain an inventory of privileged routes and verify that all are protected by deny-by-default role checks. | T-12 | App Lead |

## 10.1 Operational hardening checklist

- Use HTTPS for all browser and service traffic; redirect HTTP to HTTPS.

- Store secrets in a managed secret store or protected environment configuration; never commit secrets to source control.

- Restrict database and storage access to the minimum required service identities.

- Keep dependencies, runtime and operating system packages patched through a documented process.

- Back up important records and test restoration periodically.

- Separate development, test and production credentials and environments.

- Ensure production logs do not contain passwords, access tokens, session cookies or full payment payloads containing sensitive data.

- Review administrator access regularly and remove access when no longer required.

- Define retention and access rules for audit records and uploaded contracts.
