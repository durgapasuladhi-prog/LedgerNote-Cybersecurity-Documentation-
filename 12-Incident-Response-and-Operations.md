# 12. Incident Response and Operational Recommendations

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 12.1 Suggested response workflow

Prepare: maintain contacts, access to logs, backups and documented response procedures.

Identify: review alerts and reports; determine affected accounts, invoices, files or services.

Contain: disable compromised sessions or accounts, block abusive traffic, or restrict affected endpoints as appropriate.

Eradicate: remove malicious access, fix the underlying weakness and rotate exposed secrets where needed.

Recover: restore normal service, verify integrity and monitor for recurrence.

Learn: document the timeline, root cause, impact, evidence, actions and improvements.

## 12.2 Events that should be monitored

Repeated failed logins followed by a successful login.

Administrator login from unusual context or repeated MFA failures.

Invalid or repeated Stripe webhook events.

Invoice amount or status updates, deletions and role changes.

Denied cross-client object access attempts.

Large or repeated uploads and unusual request volume.

Repeated password reset requests.

Unexpected public access attempts to contract files.
