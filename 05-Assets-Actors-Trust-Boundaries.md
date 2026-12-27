# 5. Assets, Actors and Trust Boundaries

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 5.1 Assets

| Asset reference / name | Why it matters | Security objective |
| --- | --- | --- |
| A-01 User Credentials & Sessions | Account access and session continuity. | Confidentiality and integrity; prevent account takeover. |
| A-01 Admin Privileges & All Data | Administrator access can affect many users and records. | Strict authorization and accountability. |
| A-02 Client PII | Personal and client information. | Confidentiality, integrity and limited access. |
| A-03 Invoices & Payment Status | Financial records and payment state. | Integrity, authenticity and auditability. |
| A-04 Uploaded Contract PDFs | Confidential agreements. | Confidentiality and controlled retrieval. |
| A-05 API Keys & Sessions | Secrets and session material. | Confidentiality and safe lifecycle management. |
| A-06 Audit & Security Event Logs | Evidence of sensitive actions and investigations. | Integrity, availability and restricted access. |
| Service Availability | Ability to use the application. | Availability and resilience. |
| D-02 Email Quota & Reputation | Password reset and email delivery capability. | Availability and protection from abuse. |

Asset labels above follow the register where available. The register uses A-01 for more than one related description; this report preserves that source naming rather than silently renumbering the assets.

## 5.2 Actors

| Actor | Expected activity | Security concern |
| --- | --- | --- |
| Client user | Signs in and accesses own profile, invoices and documents. | Must not access another client's records or admin actions. |
| Administrator / Studio Admin | Performs privileged management tasks. | Account takeover or privilege misuse has broad impact. |
| External attacker / bot | Attempts credential stuffing, injection, upload abuse or endpoint misuse. | Requests may appear similar to normal traffic. |
| Stripe | Sends payment webhook events. | Webhook authenticity and replay protection must be checked. |
| Object storage provider | Stores contract documents. | Public bucket policy or predictable URLs may expose files. |
| Email provider | Delivers password reset messages. | Abuse can exhaust quota or damage sender reputation. |

## 5.3 Trust boundaries

| Boundary | Crossing / interface | Required protection |
| --- | --- | --- |
| TB-1 | Internet / client input to authentication and application API. | HTTPS, input validation, rate limits, authentication and authorization. |
| TB-2 | Application API to PostgreSQL / audit data. | Parameterized queries, least privilege, scoped access and protected logs. |
| TB-3 | Application to external services or storage; incoming Stripe webhook path. | Authenticated service calls, secret protection, private storage and verified webhook signatures. |

The boundary names and descriptions are retained from the risk register where stated. The register uses slightly different directional labels for some threats; those are kept in Appendix A.
