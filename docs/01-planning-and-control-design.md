# Phase 1 – Project Planning and Control Design

## Overview

This project was inspired by the requirements of the IT Compliance Specialist I role at Jabil, particularly control effectiveness testing, automated control assessments and security configuration compliance.

The objective is to integrate traditional IT audit practices with technical control testing and automation within an AWS-hosted Linux environment.

## Project Scope

- **Organisation:** NovaTech Solutions (fictional)
- **Environment:** AWS EC2 and Ubuntu Linux
- **Controls:** 10 IT general controls
- **Automated assessments:** 2 controls
- **Tools:** AWS, Lynis, Python, Bash, Excel, Git and GitHub
- **Framework:** NIST SP 800-53 Rev. 5

## Control Selection

Ten ITGCs were selected across access management, change management, backup management, patch management, vulnerability management and audit logging.

Two controls were selected for automation:

| Control ID | Control | Expected State |
|---|---|---|
| AC-01 | Direct root login over SSH is disabled. | `permitrootlogin no` |
| LG-01 | Linux audit service is enabled and running. | `auditd` enabled and active |

## Testing Methodology

The ITGC testing workbook documents associated risks, design and operating effectiveness test procedures, sampling methodologies, evidence requirements, pass/fail criteria and framework mappings.

The planned automated assessments will generate structured results classified as PASS, FAIL or ERROR.

## Deliverable

[ITGC Testing Workbook](../workbook/ITGC_Test_book.xlsx)

The workbook contains the Risk and Control Matrix,
design and operating effectiveness test procedures,
automated test register, evidence register, findings
log and assessment dashboard.

Assessment results were later documented in the workbook technical testing, remediation and retesting of the two selected controls were successfully performed.


## Lessons Learned

Effective control automation requires clearly defined control requirements, reliable evidence sources and measurable testing criteria.

A distinction must also be made between an actual control failure and a technical error that prevents testing from being completed.

All simulated enterprise evidence will be clearly labelled, while technical assessments will be performed against actual lab configurations.
