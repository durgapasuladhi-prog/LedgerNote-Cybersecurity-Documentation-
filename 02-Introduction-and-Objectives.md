# 2. Project Introduction and Objectives

**Prepared by:** Durga Pasuladi  
**Institution:** Princeton Institute of Engineering and Technology for Women

## 2.1 Introduction

Threat modelling is a structured method for identifying what must be protected, how an attacker might misuse a system, where trust boundaries exist and which controls reduce the risks. This project applies the STRIDE framework to LedgerNote and uses the supplied risk register as the source of the threat IDs, descriptions, scores, owners and statuses.

## 2.2 Problem statement

A web application that stores client information, invoices and confidential contracts must ensure that users can access only their own data, payment status cannot be forged, administrator functions are restricted, and sensitive information is not exposed. Weak controls in these areas can lead to unauthorized access, financial disputes, data disclosure, service disruption and loss of accountability.

## 2.3 Objectives

Identify important LedgerNote assets and the people or services that interact with them.

Describe the system boundaries and major data flows at a documentation level.

Classify the supplied threats using the STRIDE categories recorded in the risk register.

Review inherent and residual scores without changing the source values.

Prioritise risks and recommend proportionate defensive controls.

Prepare a practical hardening checklist with suggested ownership and validation evidence.

Define a test plan that can be used to verify controls when an implementation is available.

## 2.4 Intended outcome

The outcome is a reusable security assessment package: architecture view, asset and trust-boundary inventory, STRIDE analysis, risk register, prioritized hardening checklist, validation plan and implementation roadmap.
