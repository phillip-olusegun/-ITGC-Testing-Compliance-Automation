# Phase 7 – Final Project Validation

## Project Objective

Demonstrate practical ITGC testing, technical control automation,
audit evidence collection and remediation within an AWS Linux environment.

## Achievements

- Designed testing procedures and criteria for 10 ITGCs.
- Conducted Linux security assessments using Lynis.
- Developed four foundational control testing scripts using Bash and Python, and one Bash script for Lynis report evaluation.
- Identified, documented and remediated two technical control deficiencies.
- Successfully validated remediation using automated retesting.
- Maintained version-controlled audit evidence using Git and GitHub.

## Final Results

| Assessment | Baseline | Post-remediation |
|---|---|---|
| AC-01 – SSH root login restriction | FAIL | PASS |
| LG-01 – Linux audit logging | FAIL | PASS |
| Lynis hardening index | 57 | 59 |
| Lynis suggestions | 45 | 44 |
| Identified technical findings | 2 open | 2 closed |

## Key Deliverables

- [Final ITGC Testing Workbook](../workbook/ITGC_Test_book.xlsx)
- [Bash Automation Scripts](../scripts/bash/)
- [Python Automation Scripts](../scripts/python/)
- [Technical Audit Evidence](../evidence/raw/)
- [Automated Testing Results](../evidence/results/)
- [Findings Register](../findings/findings-register.md)

## Scope and Limitations

Testing covered two selected technical control requirements on one
Linux server. The remaining eight controls were not fully tested.

Historical operating effectiveness and independent design
effectiveness were not assessed.

Lynis continued to report potentially vulnerable packages, requiring
further investigation outside the selected remediation scope.

## Lessons Learned

This project strengthened my practical understanding of Linux,
AWS, Bash, Python, Git and automated ITGC testing.

It also demonstrated how traditional IT audit activities can be
supported by technical evidence collection, automated control
evaluation and repeatable remediation testing.

I used AI-assisted learning to develop and understand the scripts.

**Status: Completed**
