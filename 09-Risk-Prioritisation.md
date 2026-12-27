# 9. Risk Prioritisation

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 9.1 Recommended work order

The following is a recommended action order for project planning. It considers the source tier, inherent score, abuse case and business consequence. It does not change the source register's tier or status.

| Order | Threat ID | Source tier / score | Recommended first action |
| --- | --- | --- | --- |
| 1 | T-01 | Critical / 25 | Protect accounts: admin MFA, login throttling, strong password hashing and alerting. |
| 2 | T-11 | Critical / 25 | Enforce object-level ownership checks on every invoice/note read and update. |
| 3 | T-02 | Critical / 20 | Verify Stripe webhook signature and timestamp before processing; prevent duplicate processing. |
| 4 | T-07 | Critical / 20 | Block public bucket access; authorize file retrieval and use short-lived signed URLs. |
| 5 | T-04 | Critical / 16 | Allowlist mutable fields and calculate invoice totals/status on the server. |
| 6 | T-08 | Critical / 16 | Protect cookies, remove sensitive error details and prevent secret leakage. |
| 7 | T-03 | High / 15 | Verify the recorded mitigation with code review and regression tests. |
| 8 | T-12 | High / 15 | Apply deny-by-default server-side role checks to every admin endpoint. |
| 9 | T-09 | High / 12 | Limit request size, validate files and apply endpoint-specific rate limits. |
| 10 | T-05 | Medium / 9 | Create structured, append-only audit events for sensitive actions. |
| 11 | T-10 | Medium / 9 | Add per-account cooldowns, IP throttling and non-revealing reset responses. |
| 12 | T-06 | Medium / 6 | Persist webhook event IDs, processing status and outcomes. |

Note: the order is a proposed delivery sequence, not a claim that all controls can be completed in that exact order. Dependencies, staffing and business context may change the schedule.
