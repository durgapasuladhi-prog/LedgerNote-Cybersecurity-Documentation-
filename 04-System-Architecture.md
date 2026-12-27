# 4. System Overview and Architecture

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 4.1 Application overview

LedgerNote is modelled as a service through which clients sign in, view their own client records and invoices, and access contract documents. Administrators manage client records and perform privileged operations. The backend communicates with a relational database, private file storage, Stripe and an email provider.

## 4.2 Main functional components

| Component | Purpose | Security requirement |
| --- | --- | --- |
| Web browser / client UI | Allows clients and administrators to use LedgerNote. | Use HTTPS; do not rely on hidden UI buttons as authorization. |
| Authentication layer | Verifies user identity and manages sessions. | Strong password hashing, MFA for admins, rate limiting and secure cookies. |
| Backend API | Processes client, invoice, upload and admin requests. | Validate all inputs and enforce authorization on every request. |
| PostgreSQL database | Stores client information, invoices and related records. | Parameterized queries, least privilege, backups and access control. |
| Private object storage | Stores uploaded contract PDFs. | Block public access; authorize retrieval and use short-lived links. |
| Stripe webhook endpoint | Receives payment event notifications. | Verify signatures and timestamps; store event IDs and outcomes. |
| Email provider | Sends password reset and application emails. | Rate-limit requests and protect provider credentials. |
| Audit/security logging | Records sensitive actions and security events. | Append-only protection, access restriction and retention. |

## 4.3 High-level data-flow diagram

The following diagram is a logical view for documentation. It is not a deployment diagram and does not represent verified infrastructure.

CLIENT / ADMIN BROWSER           | HTTPS

v   INTERNET / EDGE

|           v

WEB APPLICATION           |

AUTHENTICATION + SERVER-SIDE RBAC           |

BACKEND API      |          |            |             |

v          v            v             v   DATABASE   PRIVATE FILES   STRIPE       EMAIL API

|      v

AUDIT / SECURITY LOGS    (sensitive actions and webhook outcomes)

## 4.4 Main data flows

Client/admin browser to application: credentials, session cookie, search criteria and API requests.

Application to database: authenticated and authorized reads or updates to client and invoice records.

Application to object storage: contract PDF upload and controlled retrieval.

Stripe to webhook endpoint: payment event payloads that must be authenticated before changing invoice state.

Application to email provider: password reset and notification requests.

Application to audit store: records of sensitive changes and webhook processing outcomes.
