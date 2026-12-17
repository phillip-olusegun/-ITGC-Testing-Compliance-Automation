# ITGC Testing and Compliance Automation

## Project Overview

This hands-on project integrates traditional IT audit practices with technical control testing and automation within an AWS-hosted Linux environment.

Inspired by the IT Compliance Specialist I role at Jabil, the project focuses on control design and operating effectiveness, repeatable testing procedures, security configuration assessments and automated evidence collection.

## Project Objectives

- Develop a testing methodology for 10 IT general controls.
- Define measurable pass/fail criteria and evidence requirements.
- Perform Linux security configuration assessments using Lynis.
- Automate two technical control tests using Python.
- Generate machine-readable audit evidence.
- Document control failures, exceptions, remediation and retesting.

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud infrastructure |
| Ubuntu Linux | Technical assessment environment |
| Lynis | Security configuration assessment |
| Python | Control testing automation |
| Bash | Command execution and scripting |
| JSON | Structured audit evidence |
| Excel | Audit working papers |
| Git & GitHub | Version control and documentation |
| NIST SP 800-53 Rev. 5 | Control framework mapping |

## Automated Controls

| Control ID | Control Description |
|---|---|
| AC-01 | Direct root login over SSH is disabled. |
| LG-01 | Linux audit service is enabled and running. |

## Project Documentation and Deliverables

- [Project Planning and Control Design](docs/01-planning-and-control-design.md)
- [ITGC Testing Workbook](workbook/ITGC_Test_book.xlsx)
- [Phase 2 – Lab Environment Setup](docs/02-lab-environment-setup.md)
- [Phase 2 – Supporting Evidence](evidence/screenshots/phase-2/)
- [Phase 3 – Technical Environment Setup](docs/03-technical-environment-setup.md)
- [Phase 3 – Supporting Evidence](evidence/screenshots/phase-3/)
- [Phase 4 – Security Configuration Assessment](docs/04-security-configuration-assessment.md)
- [Phase 4 – Technical Audit Evidence](evidence/raw/)
- [Phase 5 – Automated ITGC Testing](docs/05-automated-control-testing.md)
  - [Bash Testing Scripts](scripts/bash/)
  - [Python Testing Scripts](scripts/python/)
  - [Automated Testing Results](evidence/results/)

## Project Status

- [x] Project planning and scope definition
- [x] Control selection and test design
- [x] ITGC testing workbook
- [x] GitHub repository setup
- [x] AWS lab provisioning
- [x] Technical environment setup
- [x] Security configuration assessment
- [x] Automated control testing
- [ ] Findings, exceptions and remediation
- [ ] Project validation and infrastructure cleanup

## Assessment Scope and Limitations

All technical testing will be conducted against personally managed lab infrastructure. Fictional enterprise data and simulated evidence will be clearly identified.

This project is intended to demonstrate practical control assurance and automation skills rather than certify an organisation's compliance.

## Lessons Learned

Effective control automation begins with clearly defined security requirements, measurable testing criteria and reliable evidence sources.

Further technical lessons and production considerations will be documented as the project progresses.
