# ITGC Testing and Compliance Automation

## Project Overview

This project, inspired by an IT Compliance Specialist role advertised on [Speedrun Talent Network](https://speedrun-talent-network.com/jobs/it-compliance-specialist-i-jabil-1920a477), combines conventional IT auditing methodology with technical control testing, security configuration assessment and compliance automation in AWS.

## Project Objectives

- Define testing procedures and pass/fail criteria for 10 ITGCs.
- Perform Linux security assessments using Lynis.
- Automate technical control testing using Bash and Python.
- Collect and validate supporting audit evidence.
- Document control failures, exceptions, remediation and retesting.

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud infrastructure |
| Ubuntu Linux | Technical assessment environment |
| Lynis | Security configuration assessment |
| Bash and Python | Control testing and evidence automation |
| Excel | Audit working papers |
| Git and GitHub | Version control and documentation |
| SHA-256 | Evidence integrity validation |
| NIST SP 800-53 Rev. 5 | Indicative control mapping |

## Key Results

| Assessment | Baseline | Post-remediation |
|---|---|---|
| AC-01 – SSH root login restriction | FAIL | PASS |
| LG-01 – Linux audit logging | FAIL | PASS |
| Technical findings | 2 open | 2 closed |

The Lynis hardening index improved from 57 to 59 following
targeted remediation of two technical control deficiencies.
Comprehensive system hardening was outside the scope of this project.

## Project Documentation and Deliverables

### ITGC Working Papers

- [ITGC Testing Workbook – Online View](docs/workbook/README.md)
- [ITGC Testing Workbook – Excel Download](workbook/ITGC_Test_book.xlsx)

### Project Implementation Phases

- [Phase 1 – Planning and Control Design](docs/01-planning-and-control-design.md)
- [Phase 2 – Lab Environment Setup](docs/02-lab-environment-setup.md)
- [Phase 3 – Technical Environment Setup](docs/03-technical-environment-setup.md)
- [Phase 4 – Security Configuration Assessment](docs/04-security-configuration-assessment.md)
- [Phase 5 – Automated ITGC Testing](docs/05-automated-control-testing.md)
- [Phase 6 – Findings, Exceptions and Remediation](docs/06-findings-and-remediation.md)
- [Phase 7 – Final Project Validation](docs/07-final-project-validation.md)
- [Phase 8 – Infrastructure Cleanup](docs/08-infrastructure-cleanup.md)

## How to Reproduce the Tests

From the repository root on an authorized Ubuntu server with
OpenSSH, Python, Git and Lynis available:

```bash
bash scripts/bash/test_ac01.sh

bash scripts/bash/test_lg01.sh

python3 scripts/python/test_ac01.py

python3 scripts/python/test_lg01.py
```

Evaluate the existing Lynis assessment extracts:

```bash
bash scripts/bash/evaluate_lynis.sh evidence/raw/lynis-baseline-extract.dat

bash scripts/bash/evaluate_lynis.sh evidence/raw/lynis-post-remediation-extract.dat
```

Live control test exit codes: 0 = PASS, 1 = FAIL, 2 = testing error.
The Lynis evaluation script reports individual finding results.


## Evidence Collection Approach

- Screenshots document infrastructure provisioning, environment setup
  and configuration validation.
- Technical control testing is supported by timestamped Bash and Python
  outputs and machine-readable assessment extracts.
- SHA-256 integrity verification was performed on the original Lynis
  assessment files and private evidence archive.
- A [SHA-256 manifest](evidence/SHA256SUMS) was generated for all
  16 published technical evidence files on 22 December 2026.
  All files passed verification.
  assessment files and private evidence archive.
- Individual published technical evidence file hashes were not
  recorded during the original assessment.
  
## Production Considerations

In a production environment, I would implement:

- Scheduled control testing and continuous monitoring.
- Centralized and protected audit evidence storage.
- Stronger error handling and automated exception reporting.
- Independent change approval and remediation validation.

## Scope and Limitations

Ten controls were designed, but technical testing was limited to
two selected configuration requirements on one Linux server.

Historical operating effectiveness and independent design
effectiveness were not assessed. A Lynis vulnerability warning
remained outstanding.

This project demonstrates practical control assurance rather than
certifying organizational or CIS benchmark compliance.

## Lessons Learned

This project strengthened my understanding of Linux, cloud
infrastructure, scripting and automated ITGC testing.

I learned how to translate control requirements into executable
testing logic, independently validate security findings and
preserve reliable audit evidence.

I employed the use of AI tools to improve my understanding of Bash and Python, 
validated the scripts generated against actual system state rather than
trusting AI generated code at face value.

## Project Status

- [x] Planning and control design
- [x] AWS lab provisioning
- [x] Technical environment setup
- [x] Security configuration assessment
- [x] Automated ITGC testing
- [x] Findings, exceptions and remediation
- [x] Final workbook and portfolio documentation
- [x] Infrastructure cleanup
