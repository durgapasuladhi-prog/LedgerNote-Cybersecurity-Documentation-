# LedgerNote Cybersecurity Threat Model and Secure Configuration

**Security Assessment & Hardening Plan**

- **Prepared by:** Durga Pasuladi
- **Institution:** Princeton Institute of Engineering and Technology for Women
- **Project type:** Documentation-based cybersecurity assessment
- **Version:** 1.0
- **Date:** 27 December 2026

## Project overview

This project documents a cybersecurity threat-model assessment of a representative LedgerNote web application. It uses the supplied LedgerNote risk register as its primary input and applies STRIDE threat classification, risk prioritisation, defensive hardening recommendations, a proposed validation plan, incident-response guidance and an implementation roadmap.

## Important scope note

This is a documentation project. It describes a representative LedgerNote web application and recommends defensive controls. It does **not** claim that a live application was deployed, penetration-tested, scanned or technically configured. Items marked Open or Planned remain unresolved in the supplied register. The item marked Mitigated (T-03) still requires implementation evidence and regression testing before it can be treated as verified.

## Project contents

| File | Description |
|---|---|
| `01-Executive-Summary.md` | Project summary and key findings |
| `02-Introduction-and-Objectives.md` | Introduction, problem statement and objectives |
| `03-Scope-Assumptions-Limitations.md` | Scope, assumptions and limitations |
| `04-System-Architecture.md` | System overview, components and data flows |
| `05-Assets-Actors-Trust-Boundaries.md` | Assets, actors and trust boundaries |
| `06-STRIDE-Threat-Analysis.md` | STRIDE framework and threat-by-threat analysis |
| `07-Risk-Assessment-Methodology.md` | Scoring approach and status interpretation |
| `08-Risk-Register-Analysis.md` | Risk summary and source risk register |
| `09-Risk-Prioritisation.md` | Recommended action order |
| `10-Security-Hardening-Checklist.md` | Hardening controls H-01 to H-15 |
| `11-Testing-and-Validation.md` | Proposed validation cases and evidence |
| `12-Incident-Response-and-Operations.md` | Incident response and monitoring |
| `13-Implementation-Roadmap.md` | Phased implementation roadmap |
| `14-Conclusion-and-Appendices.md` | Conclusion, full threat register, glossary and evidence checklist |

## Risk summary

The supplied register contains 12 threats: 6 Critical, 3 High and 3 Medium. The highest inherent scores are T-01 (credential stuffing and weak administrator logins) and T-11 (IDOR), both scored 25. T-02 (forged Stripe webhooks) and T-07 (public or guessable contract PDF links) are scored 20 and classified Critical.

## STRIDE categories

- **Spoofing**
- **Tampering**
- **Repudiation**
- **Information Disclosure**
- **Denial of Service**
- **Elevation of Privilege**

## How to use this repository

Read the files in numerical order, starting with this README. The threat IDs, scores, risk tiers, residual scores, owners and statuses are retained from the supplied risk register. Recommendations added by the report are identified as proposed controls and should be reviewed by the project owner.

## Author

**Durga Pasuladi**  
Princeton Institute of Engineering and Technology for Women
