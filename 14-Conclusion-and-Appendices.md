# Conclusion and Appendices

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

# 14. Conclusion

The LedgerNote risk register identifies threats across authentication, authorization, invoice integrity, payment processing, confidential file storage, application error handling, service availability and auditability. The most urgent risks by inherent score are credential stuffing (T-01) and IDOR (T-11), both scored 25 and classified Critical. Payment webhook forgery (T-02) and public contract links (T-07) are also Critical with scores of 20.

The recommended approach is to strengthen identity and access controls first, protect financial state transitions, keep contract files private, prevent sensitive data leakage, limit resource abuse and preserve reliable audit evidence. The register's source statuses have been preserved. The project should move an item to Mitigated or Closed only after implementation evidence, successful validation and risk-owner approval are available.

This document provides a complete documentation baseline for a threat-modelling and secure-configuration project. It is not a certification of the security of a deployed application.

---

# Appendix A – Full Risk Register

The table below reproduces the complete source register, including abuse case, trust boundary, proportionate control, owner, status and Hardening IDs. Text and values are retained from the uploaded CSV.

## T-01 – Credential stuffing & weak admin logins

| Field | Source value |
| --- | --- |
| STRIDE | Spoofing |
| Asset | A-01 User Credentials & Sessions |
| Trust Boundary | TB-1 · Internet → Auth Layer |
| Abuse Case | A bot replays leaked email/password pairs from another breach against /api/login until it signs into a Studio Admin or client account without triggering any alert or MFA prompt. |
| Likelihood (1–5) | 5 |
| Impact (1–5) | 5 |
| Inherent Score | 25 |
| Risk Tier | Critical |
| Residual Score | 8 |
| Proportionate Control | Enforce MFA for admins, strong password hashing & rate limits |
| Owner | App Lead |
| Status | Planned |
| Hardening IDs | H-01; H-04; H-11 |

## T-02 – Forged Stripe payment webhook events

| Field | Source value |
| --- | --- |
| STRIDE | Spoofing |
| Asset | A-03 Invoices & Payment Status |
| Trust Boundary | TB-3 → TB-1 · External Webhook |
| Abuse Case | An attacker discovers POST /webhooks/stripe and sends a crafted JSON payload claiming invoice #408 is paid. Without signature verification, the backend marks an unpaid $4,500 invoice as settled. |
| Likelihood (1–5) | 4 |
| Impact (1–5) | 5 |
| Inherent Score | 20 |
| Risk Tier | Critical |
| Residual Score | 4 |
| Proportionate Control | Verify raw-body HMAC signature & reject stale timestamps |
| Owner | Backend Dev |
| Status | Planned |
| Hardening IDs | H-02; H-12 |

## T-03 – SQL injection via search or sort parameters

| Field | Source value |
| --- | --- |
| STRIDE | Tampering |
| Asset | A-02 Client PII & A-03 Invoices |
| Trust Boundary | TB-1 → TB-2 · API → PostgreSQL |
| Abuse Case | An authenticated client submits a manipulated sort query (e.g., ?sort=id;DROP TABLE invoices--) to an endpoint that builds SQL strings by concatenation, reading or modifying other clients’ records. |
| Likelihood (1–5) | 3 |
| Impact (1–5) | 5 |
| Inherent Score | 15 |
| Risk Tier | High |
| Residual Score | 4 |
| Proportionate Control | Parameterised queries & strict column allowlists |
| Owner | Backend Dev |
| Status | Mitigated |
| Hardening IDs | H-06 |

## T-04 – Client tampers with invoice totals or status in POST/PATCH

| Field | Source value |
| --- | --- |
| STRIDE | Tampering |
| Asset | A-03 Invoices & Payment Status |
| Trust Boundary | TB-1 · Client Input → API |
| Abuse Case | Using browser DevTools, a client alters the JSON body of PATCH /api/invoices/92 to add {"status":"paid","amount_cents":100}. Because the handler spreads req.body straight into the update, the database accepts the forged values. |
| Likelihood (1–5) | 4 |
| Impact (1–5) | 4 |
| Inherent Score | 16 |
| Risk Tier | Critical |
| Residual Score | 3 |
| Proportionate Control | Strict schema validation (allowlist DTOs) & server-side totals |
| Owner | Backend Dev |
| Status | Open |
| Hardening IDs | H-07 |

## T-05 – No audit trail for invoice deletions or role changes

| Field | Source value |
| --- | --- |
| STRIDE | Repudiation |
| Asset | A-06 Audit & Security Event Logs |
| Trust Boundary | TB-1 → TB-2 · API → Audit Log |
| Abuse Case | An invoice is deleted or a client email address is changed during a dispute. With only console.log() messages rotated locally, the studio cannot establish who made the change, from where, or when. |
| Likelihood (1–5) | 3 |
| Impact (1–5) | 3 |
| Inherent Score | 9 |
| Risk Tier | Medium |
| Residual Score | 2 |
| Proportionate Control | Structured append-only audit logging for sensitive actions |
| Owner | Platform / Ops |
| Status | Open |
| Hardening IDs | H-12 |

## T-06 – Missing payment webhook history hides billing disputes

| Field | Source value |
| --- | --- |
| STRIDE | Repudiation |
| Asset | A-03 Invoices & Payment Status |
| Trust Boundary | TB-3 → TB-1 · Webhook → Audit |
| Abuse Case | A client claims they paid twice, or a Stripe retry arrives after a timeout. Without storing Stripe event IDs and processing outcomes, the team cannot prove which events settled the invoice. |
| Likelihood (1–5) | 3 |
| Impact (1–5) | 2 |
| Inherent Score | 6 |
| Risk Tier | Medium |
| Residual Score | 1 |
| Proportionate Control | Persist immutable webhook event receipts |
| Owner | Backend Dev |
| Status | Planned |
| Hardening IDs | H-02; H-12 |

## T-07 – Public or guessable S3 links expose confidential contract PDFs

| Field | Source value |
| --- | --- |
| STRIDE | Information Disclosure |
| Asset | A-04 Uploaded Contract PDFs |
| Trust Boundary | TB-1 → TB-3 · Storage Exposure |
| Abuse Case | Contract PDFs are uploaded with predictable filenames (client-acme-contract.pdf) inside a bucket with public read enabled. Anyone guessing URLs or reading search indexes downloads confidential agreements. |
| Likelihood (1–5) | 4 |
| Impact (1–5) | 5 |
| Inherent Score | 20 |
| Risk Tier | Critical |
| Residual Score | 4 |
| Proportionate Control | Block public bucket access & serve via 5-minute pre-signed URLs |
| Owner | Platform / Ops |
| Status | Open |
| Hardening IDs | H-05; H-08 |

## T-08 – Stack traces, secrets, or session cookies leak in responses

| Field | Source value |
| --- | --- |
| STRIDE | Information Disclosure |
| Asset | A-05 API Keys & A-01 Sessions |
| Trust Boundary | TB-1 · App → Browser / Logs |
| Abuse Case | An unhandled exception returns a full Node stack trace with database hostnames, or a session cookie lacks HttpOnly/Secure flags and is read by a cross-site script or over plain HTTP on public Wi-Fi. |
| Likelihood (1–5) | 4 |
| Impact (1–5) | 4 |
| Inherent Score | 16 |
| Risk Tier | Critical |
| Residual Score | 3 |
| Proportionate Control | Hardened cookie flags, CSP headers & safe error handler |
| Owner | App Lead |
| Status | Planned |
| Hardening IDs | H-03; H-04; H-14 |

## T-09 – Oversized file uploads or unthrottled PDF routes exhaust server memory

| Field | Source value |
| --- | --- |
| STRIDE | Denial of Service |
| Asset | Service Availability |
| Trust Boundary | Internet → TB-1 · Edge |
| Abuse Case | An attacker repeatedly posts 200 MB files or triggers thousands of expensive invoice search queries per minute, crashing the Node.js process via out-of-memory errors and locking out paying clients. |
| Likelihood (1–5) | 4 |
| Impact (1–5) | 3 |
| Inherent Score | 12 |
| Risk Tier | High |
| Residual Score | 4 |
| Proportionate Control | Request size limits, MIME checks & tiered rate limiting |
| Owner | Platform / Ops |
| Status | Open |
| Hardening IDs | H-01; H-09 |

## T-10 – Email flooding via unthrottled password reset requests

| Field | Source value |
| --- | --- |
| STRIDE | Denial of Service |
| Asset | D-02 Email Quota & Reputation |
| Trust Boundary | TB-1 → TB-3 · Email API |
| Abuse Case | A bot hammers POST /api/auth/reset-password thousands of times for arbitrary addresses, draining the Resend monthly quota, spamming customers, and blocking legitimate login recovery emails. |
| Likelihood (1–5) | 3 |
| Impact (1–5) | 3 |
| Inherent Score | 9 |
| Risk Tier | Medium |
| Residual Score | 2 |
| Proportionate Control | Per-email cooldown, IP throttling & constant-time response |
| Owner | Backend Dev |
| Status | Open |
| Hardening IDs | H-01; H-11 |

## T-11 – Broken Object-Level Authorisation (IDOR) on invoices & notes

| Field | Source value |
| --- | --- |
| STRIDE | Elevation of Privilege |
| Asset | A-02 Client PII & A-03 Invoices |
| Trust Boundary | TB-1 · Auth → Data Scope |
| Abuse Case | Client A logs in normally and views /api/invoices/1042. Curious, they change the URL to /api/invoices/1043. Because the endpoint only checks "is logged in?" and skips ownership verification, Client B’s invoice appears. |
| Likelihood (1–5) | 5 |
| Impact (1–5) | 5 |
| Inherent Score | 25 |
| Risk Tier | Critical |
| Residual Score | 4 |
| Proportionate Control | Mandatory server-side ownership checks & UUID identifiers |
| Owner | Backend Dev |
| Status | Open |
| Hardening IDs | H-05; H-13 |

## T-12 – Missing role guard allows normal client to hit admin routes

| Field | Source value |
| --- | --- |
| STRIDE | Elevation of Privilege |
| Asset | A-01 Admin Privileges & All Data |
| Trust Boundary | TB-1 · Auth Middleware |
| Abuse Case | The React UI hides the "Delete Client" and "Export All Invoices" buttons from normal clients, but the backend API route /api/admin/clients forgets to attach requireRole("admin"), letting any client call it directly via curl. |
| Likelihood (1–5) | 3 |
| Impact (1–5) | 5 |
| Inherent Score | 15 |
| Risk Tier | High |
| Residual Score | 4 |
| Proportionate Control | Deny-by-default server-side RBAC middleware |
| Owner | App Lead |
| Status | Planned |
| Hardening IDs | H-05; H-10; H-15 |

---

# Appendix B – Glossary

| Term | Meaning |
| --- | --- |
| API | Application Programming Interface; a defined way for software components to communicate. |
| Authentication | Verifying who a user or service is. |
| Authorization | Determining what an authenticated user is allowed to do. |
| BOLA / IDOR | Broken Object-Level Authorization / Insecure Direct Object Reference; a user accesses another user's object by changing an identifier when ownership checks are missing. |
| CSP | Content Security Policy; a browser security mechanism that restricts permitted content sources. |
| DTO | Data Transfer Object; a defined request/response structure used to control accepted fields. |
| HMAC | Hash-based Message Authentication Code; a mechanism used to verify message authenticity and integrity. |
| MFA | Multi-Factor Authentication; sign-in using more than one factor. |
| RBAC | Role-Based Access Control; permissions assigned according to roles. |
| STRIDE | Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. |
| Webhook | An HTTP callback used by one service to notify another service about an event. |
| Pre-signed URL | A time-limited URL that grants controlled access to a stored object. |

---

# Appendix C – Evidence Checklist

- Approved architecture and data-flow diagram.

- Approved asset inventory and trust-boundary definitions.

- Risk register reviewed by owners.

- Evidence that T-03 SQL injection mitigation is implemented and tested.

- Admin MFA and login rate-limit test evidence.

- Object-level authorization test evidence for invoices, notes and files.

- Stripe webhook signature and replay test evidence.

- Invoice amount/status tampering test evidence.

- Private storage policy and signed URL expiry evidence.

- Cookie, safe-error and security-header review evidence.

- Upload size/type and password-reset throttling test evidence.

- Audit log integrity and webhook event-history evidence.

- Risk owner approval for residual risk and closure decisions.

- Final report reviewed and dated.

---

# Source and Preparation Note

Primary project input: ledgernote-risk-register.csv supplied by the project owner in this conversation. Threat descriptions, source scores, tiers, residual scores, proportionate controls, owners, statuses and Hardening ID references were transcribed from that file. Explanatory text, architecture interpretation, validation activities, roadmap and the proposed H-01 to H-15 control descriptions are documentation recommendations prepared for this project and should be reviewed by the project owner.
