# 8. Risk Register Analysis

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 8.1 Risk summary

| Measure | Register result |
| --- | --- |
| Total threats | 12 |
| Critical | 6 |
| High | 3 |
| Medium | 3 |
| Open | 6 |
| Planned | 5 |
| Mitigated | 1 |

## 8.2 Full risk register (source values)

| ID | Threat | STRIDE | L | I | Inherent | Tier | Residual | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | Credential stuffing & weak admin logins | Spoofing | 5 | 5 | 25 | Critical | 8 | App Lead | Planned |
| T-02 | Forged Stripe payment webhook events | Spoofing | 4 | 5 | 20 | Critical | 4 | Backend Dev | Planned |
| T-03 | SQL injection via search or sort parameters | Tampering | 3 | 5 | 15 | High | 4 | Backend Dev | Mitigated |
| T-04 | Client tampers with invoice totals or status in POST/PATCH | Tampering | 4 | 4 | 16 | Critical | 3 | Backend Dev | Open |
| T-05 | No audit trail for invoice deletions or role changes | Repudiation | 3 | 3 | 9 | Medium | 2 | Platform / Ops | Open |
| T-06 | Missing payment webhook history hides billing disputes | Repudiation | 3 | 2 | 6 | Medium | 1 | Backend Dev | Planned |
| T-07 | Public or guessable S3 links expose confidential contract PDFs | Information Disclosure | 4 | 5 | 20 | Critical | 4 | Platform / Ops | Open |
| T-08 | Stack traces, secrets, or session cookies leak in responses | Information Disclosure | 4 | 4 | 16 | Critical | 3 | App Lead | Planned |
| T-09 | Oversized file uploads or unthrottled PDF routes exhaust server memory | Denial of Service | 4 | 3 | 12 | High | 4 | Platform / Ops | Open |
| T-10 | Email flooding via unthrottled password reset requests | Denial of Service | 3 | 3 | 9 | Medium | 2 | Backend Dev | Open |
| T-11 | Broken Object-Level Authorisation (IDOR) on invoices & notes | Elevation of Privilege | 5 | 5 | 25 | Critical | 4 | Backend Dev | Open |
| T-12 | Missing role guard allows normal client to hit admin routes | Elevation of Privilege | 3 | 5 | 15 | High | 4 | App Lead | Planned |

## 8.3 Risk interpretation

T-01 and T-11 share the highest inherent score (25). T-01 concerns account takeover through credential stuffing and weak administrator login protection. T-11 concerns access to another client's invoice through missing object-level authorization. These should be treated as immediate priorities because both can undermine access control.

T-02 and T-07 have inherent scores of 20. One threatens the integrity of payment status; the other threatens confidentiality of contract documents. T-04 and T-08 each have an inherent score of 16 and are also marked Critical in the source register.

The register's residual values are retained without interpreting them as proof of control effectiveness. Residual risk should be accepted only after controls are implemented, tested and approved by the appropriate owner.
