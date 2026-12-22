# Phase 1 – Project Planning and Control Design

## Overview

This project was inspired by an IT Compliance Specialist role advertised on [Speedrun Talent Network](https://speedrun-talent-network.com/jobs/it-compliance-specialist-i-jabil-1920a477). 

The objective is to combine conventional IT audit practices with technical control testing and automation within an AWS - hosted Linux environment.

## Project Scope

- **Organisation:** NovaTech Solutions (fictional)
- **Environment:** AWS EC2 and Ubuntu Linux
- **Controls:** 10 IT general controls
- **Automated assessments:** 2 controls
- **Tools:** AWS, Lynis, Python, Bash, Excel, Git and GitHub
- **Framework:** NIST SP 800-53 Rev. 5

## Control Selection

Ten ITGCs were selected across access management, change management, backup management, patch management, vulnerability management and audit logging.

### Selected IT General Controls

| Control ID | Domain | Control Description |
|---|---|---|
| AC-01 | Access Management | Direct root SSH login is disabled; administrators use named accounts. |
| AC-02 | Access Management | Privileged access is approved before being granted. |
| AC-03 | Access Management | Quarterly access reviews remove inappropriate access. |
| CM-01 | Change Management | Production changes must be approved before implementation. |
| CM-02 | Change Management | Production changes must be tested before deployment. |
| BK-01 | Backup Management | Backups performed according to approved schedule. |
| BK-02 | Backup Management | Backup restoration tests are performed periodically. |
| PM-01 | Patch Management | Security patches must be applied within established timelines. |
| VM-01 | Vulnerability Management | Vulnerabilities remediated within agreed SLAs. |
| LG-01 | Audit Logging | Linux audit service is enabled and running. |

### Controls Selected for Automation

Two controls were selected for automated testing:

| Control ID | Test Requirement | Expected State |
|---|---|---|
| AC-01 | Direct root SSH login restriction | `permitrootlogin no` |
| LG-01 | Linux audit logging service status | `auditd` installed, enabled and active |

AC-01 automated testing was limited to root SSH login restriction.
The remaining eight controls were documented but not tested.

## Testing Methodology

The ITGC testing workbook documents associated risks, design and operating effectiveness test procedures, sampling methodologies,
evidence requirements, pass/fail criteria and framework mappings.

The planned automated assessments will generate structured results classified as PASS, FAIL or ERROR.

## Deliverable

- [ITGC Testing Workbook – Online View](workbook/README.md)
- [ITGC Testing Workbook – Excel Download](../workbook/ITGC_Test_book.xlsx)

The workbook contains the Risk and Control Matrix, design and operating effectiveness test procedures,
automated test register, evidence register, findings
log and assessment dashboard.

Assessment results were subsequently documented in the workbook following the testing, remediation and retesting of the two selected controls.


## Lessons Learned

Effective control automation requires clearly defined control requirements, reliable evidence sources and measurable testing criteria.

A distinction must also be made between an actual control failure and a technical error that prevents testing from being completed.

All simulated enterprise evidence will be clearly labelled, while technical assessments will be performed against actual lab configurations.
