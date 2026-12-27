<<<<<<< HEAD
# LedgerNote – Cybersecurity Risk Assessment and Management System

## Project Overview
LedgerNote is a Python-based cybersecurity risk assessment and management system designed to identify, evaluate, classify, monitor, and report cybersecurity risks.

The system calculates risk scores based on likelihood and impact, classifies risks into different severity levels, and provides recommendations to help prioritize security improvements.

## Project Details

- **Project Name:** LedgerNote – Cybersecurity Risk Assessment and Management System
- **Developed By:** Durga Pasuladi
- **Institute:** Princeton Institute of Engineering and Technology for Women
- **Department:** CSE – Cybersecurity

## Objectives

1. Identify common cybersecurity risks.
2. Calculate risk scores automatically.
3. Classify risks according to severity.
4. Store risk information securely in SQLite.
5. Generate cybersecurity risk reports.
6. Display risk information through a graphical dashboard.
7. Identify HIGH and CRITICAL risks using automatic alerts.

## Technologies Used

- Python
- SQLite Database
- HTML
- CSS
- CSV
- ReportLab
- Visual Studio Code
- GitHub

## Risk Assessment Methodology

Risk Score = Likelihood × Impact

Both likelihood and impact are rated from 1 to 5.

| Risk Score | Risk Level |
|---|---|
| 20–25 | CRITICAL |
| 15–19 | HIGH |
| 8–14 | MEDIUM |
| 1–7 | LOW |

## Sample Cybersecurity Risks

1. Weak Password Policy
2. Phishing Attack
3. Malware Infection
4. Unauthorized Access
5. Data Breach
6. SQL Injection
7. Denial of Service Attack
8. Insider Threat

## Project Features

- Cybersecurity Risk Assessment
- Automatic Risk Score Calculation
- Risk Classification
- SQLite Database Integration
- CSV Data Storage
- Risk Report Generation
- Graphical Risk Dashboard
- PDF Report Export
- Risk Search
- Automatic Risk Alerts
- Update Risk Records
- Delete Risk Records
- Input Validation

## Project Structure

```text
LedgerNote/
│
├── practical/
│   ├── database_setup.py
│   ├── risk_assessment.py
│   ├── risk_report.py
│   ├── dashboard.py
│   ├── pdf_export.py
│   ├── risk_search.py
│   ├── risk_alert.py
│   ├── update_risk.py
│   ├── delete_risk.py
│   └── input_validation.py
│
├── database/
│   └── ledgernote.db
│
├── data/
│   └── risk_register.csv
│
├── requirements.txt
└── README.md
```

## Installation and Execution

### 1. Install Python

Install Python 3 or later.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create Database

```bash
python practical/database_setup.py
```

### 4. Run Risk Assessment

```bash
python practical/risk_assessment.py
```

### 5. View Risk Report

```bash
python practical/risk_report.py
```

### 6. Open Dashboard

```bash
python practical/dashboard.py
```

### 7. Generate PDF Report

```bash
python practical/pdf_export.py
```

## Expected Outcome

LedgerNote provides a simple system for recording cybersecurity risks, calculating risk scores, prioritizing security issues, and generating reports for security monitoring and risk management.

## Conclusion

LedgerNote demonstrates how Python programming and database technologies can support cybersecurity risk assessment and management. It provides a practical foundation for identifying and prioritizing common cybersecurity risks.

## Author

**Durga Pasuladi**

=======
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
>>>>>>> origin/main
Princeton Institute of Engineering and Technology for Women
