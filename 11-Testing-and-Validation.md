# 11. Testing and Validation Plan

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

Because this is a documentation project, the cases below are proposed validation steps. They are not test results. Execute them only in an authorized development or test environment when the application exists.

| Test ID | Threat / control | Validation activity | Expected result |
| --- | --- | --- | --- |
| V-01 | T-01 / H-04 / H-11 | Attempt repeated failed logins in a test account; confirm throttling, MFA for admins and security event generation. | Rate limit activates; admin MFA is required; no sensitive account details are disclosed. |
| V-02 | T-02 / H-02 | Send a test webhook with an invalid signature and a stale timestamp. | Request is rejected; invoice status remains unchanged; rejection is logged. |
| V-03 | T-03 / H-06 | Submit special characters and SQL-like values in search/sort fields in a test environment. | Input is safely handled; no unintended query execution or cross-client data exposure occurs. |
| V-04 | T-04 / H-07 | Modify amount and status fields in a client invoice update request. | Protected fields are rejected or ignored; server-calculated values remain authoritative. |
| V-05 | T-05 / H-12 | Perform a test invoice deletion or role change and inspect audit records. | Actor, action, target, timestamp and outcome are recorded and protected. |
| V-06 | T-06 / H-02 / H-12 | Replay a test webhook event and inspect event history. | Duplicate event is not applied twice; event ID and processing outcome are stored. |
| V-07 | T-07 / H-05 / H-08 | Try to retrieve a contract without authorization and inspect storage access policy. | Public access is blocked; unauthorized download is denied; authorized link expires. |
| V-08 | T-08 / H-03 / H-14 | Inspect cookie attributes and trigger a controlled application error. | Cookie flags are appropriate; response contains no stack trace, secret or internal hostname. |
| V-09 | T-09 / H-01 / H-09 | Upload a file exceeding the allowed size and send repeated expensive requests. | Requests are rejected or throttled without exhausting service resources. |
| V-10 | T-10 / H-01 / H-11 | Submit repeated password reset requests for a test email address. | Cooldown and throttling apply; response does not reveal whether the address exists. |
| V-11 | T-11 / H-05 / H-13 | Sign in as Client A and attempt to access Client B's invoice or file by changing the identifier. | Access is denied; the event is logged where appropriate. |
| V-12 | T-12 / H-10 / H-15 | Call admin API routes directly using a normal client account, without using the UI. | Server denies the request; UI hiding alone is not considered a control. |

## 11.1 Evidence to collect

Test case ID, date, tester and environment.

Request/response evidence with secrets and personal data redacted.

Relevant application or security log entries.

Configuration screenshots or exported policy evidence where applicable.

Pass/fail result, defect reference and retest result.

Approver and date for risk acceptance or closure.

## 11.2 Acceptance criteria

A control should be marked verified only when its configuration or implementation has been reviewed and the relevant test has passed. A failed test should create a tracked issue with an owner and due date. Risk status should be updated only by an authorized risk owner, with supporting evidence.
