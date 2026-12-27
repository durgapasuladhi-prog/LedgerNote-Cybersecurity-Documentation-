# 1. Executive Summary

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

LedgerNote is treated in this assessment as a small web application that supports client accounts, client information, invoice management, payment status updates, contract PDF uploads, administrator functions and email-based password recovery. It integrates with Stripe for payment processing and uses cloud object storage and an email provider.

The supplied risk register contains 12 threats. Based on the recorded Risk Tier values, the register contains 6 Critical, 3 High and 3 Medium risks. The highest inherent scores are T-01 and T-11 (25 each), followed by T-02 and T-07 (20 each).

| Risk tier | Count | Meaning for this project |
| --- | --- | --- |
| Critical | 6 | Address first; these risks can expose sensitive records, permit account takeover or undermine payment and administrative integrity. |
| High | 3 | Address after immediate Critical-risk actions, with owners and target dates. |
| Medium | 3 | Plan proportionate controls and retain evidence of review. |

The most important themes are account protection, server-side authorization, trustworthy payment notifications, integrity of invoice data, private contract storage, safe handling of secrets and sessions, and reliable audit records. The recommended plan is to work from the highest-impact abuse cases, assign an owner to every control, and verify each control with repeatable tests.

## Key findings

Credential stuffing and weak administrator logins (T-01) have an inherent score of 25 and are Critical.

Broken Object-Level Authorisation (IDOR) (T-11) also scores 25 and is Critical.

Forged Stripe webhook events (T-02) and public or guessable contract PDF links (T-07) each score 20 and are Critical.

Invoice field tampering (T-04) and information leakage through responses, secrets or cookies (T-08) each score 16 and are Critical.

The register marks T-03 SQL injection as Mitigated; validation evidence is still required.

The register contains 6 Open, 5 Planned and 1 Mitigated item.
