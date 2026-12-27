# 3. Scope, Assumptions and Limitations

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 3.1 In scope

User and administrator authentication and session handling.

Client personal information, invoices and payment status.

Stripe payment webhook processing.

Contract PDF upload and retrieval through cloud object storage.

Administrator-only API routes and role-based access control.

Password reset email flows, audit logs and service availability.

API responses, application errors, secrets and security headers.

## 3.2 Out of scope

Building or deploying a functioning LedgerNote application.

Executing a penetration test or vulnerability scan against a live target.

Reviewing source code, cloud account settings, Stripe dashboard settings or production logs.

Legal, privacy or regulatory compliance certification.

Confirming that a control is implemented solely because it appears in a proposed checklist.

## 3.3 Assumptions

LedgerNote is modelled as a browser-based application with backend API endpoints and a PostgreSQL database, as reflected in the supplied threat descriptions.

Stripe is the external payment gateway named in the supplied register.

S3-style object storage and an email API are used as representative external services because these are named in the source register.

The application has client and administrator roles.

The abuse cases are treated as scenarios to assess, not proof that an attack has occurred.

## 3.4 Limitations

The source register does not provide architecture diagrams, source-code evidence, test results, dates, target completion dates or detailed control implementation evidence. Therefore, this report does not invent those facts. Where this report adds a suggested control mapping, it is explicitly presented as a recommendation for the project team to approve.
