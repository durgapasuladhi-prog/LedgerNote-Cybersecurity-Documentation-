# 6. STRIDE Threat Analysis

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

STRIDE is a threat-classification framework: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. The primary STRIDE category for each threat is reproduced from the uploaded register.

| STRIDE category | Meaning | LedgerNote examples |
| --- | --- | --- |
| Spoofing | Pretending to be a legitimate user or service. | T-01 credential stuffing; T-02 forged Stripe webhook. |
| Tampering | Unauthorized modification of data or requests. | T-03 SQL injection; T-04 invoice amount/status manipulation. |
| Repudiation | A user can deny an action because reliable evidence is missing. | T-05 missing audit trail; T-06 missing webhook history. |
| Information Disclosure | Sensitive information is exposed to an unauthorized party. | T-07 public contract links; T-08 secrets/session leakage. |
| Denial of Service | A service or resource becomes unavailable. | T-09 oversized uploads; T-10 password reset email flooding. |
| Elevation of Privilege | A user obtains access beyond their permitted role or data scope. | T-11 IDOR; T-12 missing admin role guard. |

## 6.1 Threat-by-threat analysis

### T-01 – Credential stuffing & weak admin logins

STRIDE: Spoofing | Asset: A-01 User Credentials & Sessions | Trust boundary: TB-1 · Internet → Auth Layer

Abuse case: A bot replays leaked email/password pairs from another breach against /api/login until it signs into a Studio Admin or client account without triggering any alert or MFA prompt.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Enforce MFA for admins, strong password hashing & rate limits

### T-02 – Forged Stripe payment webhook events

STRIDE: Spoofing | Asset: A-03 Invoices & Payment Status | Trust boundary: TB-3 → TB-1 · External Webhook

Abuse case: An attacker discovers POST /webhooks/stripe and sends a crafted JSON payload claiming invoice #408 is paid. Without signature verification, the backend marks an unpaid $4,500 invoice as settled.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Verify raw-body HMAC signature & reject stale timestamps

### T-03 – SQL injection via search or sort parameters

STRIDE: Tampering | Asset: A-02 Client PII & A-03 Invoices | Trust boundary: TB-1 → TB-2 · API → PostgreSQL

Abuse case: An authenticated client submits a manipulated sort query (e.g., ?sort=id;DROP TABLE invoices--) to an endpoint that builds SQL strings by concatenation, reading or modifying other clients’ records.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Parameterised queries & strict column allowlists

### T-04 – Client tampers with invoice totals or status in POST/PATCH

STRIDE: Tampering | Asset: A-03 Invoices & Payment Status | Trust boundary: TB-1 · Client Input → API

Abuse case: Using browser DevTools, a client alters the JSON body of PATCH /api/invoices/92 to add {"status":"paid","amount_cents":100}. Because the handler spreads req.body straight into the update, the database accepts the forged values.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Strict schema validation (allowlist DTOs) & server-side totals

### T-05 – No audit trail for invoice deletions or role changes

STRIDE: Repudiation | Asset: A-06 Audit & Security Event Logs | Trust boundary: TB-1 → TB-2 · API → Audit Log

Abuse case: An invoice is deleted or a client email address is changed during a dispute. With only console.log() messages rotated locally, the studio cannot establish who made the change, from where, or when.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Structured append-only audit logging for sensitive actions

### T-06 – Missing payment webhook history hides billing disputes

STRIDE: Repudiation | Asset: A-03 Invoices & Payment Status | Trust boundary: TB-3 → TB-1 · Webhook → Audit

Abuse case: A client claims they paid twice, or a Stripe retry arrives after a timeout. Without storing Stripe event IDs and processing outcomes, the team cannot prove which events settled the invoice.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Persist immutable webhook event receipts

### T-07 – Public or guessable S3 links expose confidential contract PDFs

STRIDE: Information Disclosure | Asset: A-04 Uploaded Contract PDFs | Trust boundary: TB-1 → TB-3 · Storage Exposure

Abuse case: Contract PDFs are uploaded with predictable filenames (client-acme-contract.pdf) inside a bucket with public read enabled. Anyone guessing URLs or reading search indexes downloads confidential agreements.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Block public bucket access & serve via 5-minute pre-signed URLs

### T-08 – Stack traces, secrets, or session cookies leak in responses

STRIDE: Information Disclosure | Asset: A-05 API Keys & A-01 Sessions | Trust boundary: TB-1 · App → Browser / Logs

Abuse case: An unhandled exception returns a full Node stack trace with database hostnames, or a session cookie lacks HttpOnly/Secure flags and is read by a cross-site script or over plain HTTP on public Wi-Fi.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Hardened cookie flags, CSP headers & safe error handler

### T-09 – Oversized file uploads or unthrottled PDF routes exhaust server memory

STRIDE: Denial of Service | Asset: Service Availability | Trust boundary: Internet → TB-1 · Edge

Abuse case: An attacker repeatedly posts 200 MB files or triggers thousands of expensive invoice search queries per minute, crashing the Node.js process via out-of-memory errors and locking out paying clients.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Request size limits, MIME checks & tiered rate limiting

### T-10 – Email flooding via unthrottled password reset requests

STRIDE: Denial of Service | Asset: D-02 Email Quota & Reputation | Trust boundary: TB-1 → TB-3 · Email API

Abuse case: A bot hammers POST /api/auth/reset-password thousands of times for arbitrary addresses, draining the Resend monthly quota, spamming customers, and blocking legitimate login recovery emails.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Per-email cooldown, IP throttling & constant-time response

### T-11 – Broken Object-Level Authorisation (IDOR) on invoices & notes

STRIDE: Elevation of Privilege | Asset: A-02 Client PII & A-03 Invoices | Trust boundary: TB-1 · Auth → Data Scope

Abuse case: Client A logs in normally and views /api/invoices/1042. Curious, they change the URL to /api/invoices/1043. Because the endpoint only checks "is logged in?" and skips ownership verification, Client B’s invoice appears.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Mandatory server-side ownership checks & UUID identifiers

### T-12 – Missing role guard allows normal client to hit admin routes

STRIDE: Elevation of Privilege | Asset: A-01 Admin Privileges & All Data | Trust boundary: TB-1 · Auth Middleware

Abuse case: The React UI hides the "Delete Client" and "Export All Invoices" buttons from normal clients, but the backend API route /api/admin/clients forgets to attach requireRole("admin"), letting any client call it directly via curl.

Security objective: prevent the described unauthorized action, detect attempts where practical, and preserve evidence for investigation.

Source control: Deny-by-default server-side RBAC middleware
