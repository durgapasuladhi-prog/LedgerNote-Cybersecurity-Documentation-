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

Princeton Institute of Engineering and Technology for Women
