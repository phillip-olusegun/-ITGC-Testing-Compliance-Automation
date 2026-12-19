# Phase 5 – Automated ITGC Testing

## Objective

Automate selected ITGC testing procedures using Bash and Python to improve testing efficiency, consistency and evidence collection.

## Implementation

Developed four scripts to evaluate two Linux security controls against predefined pass/fail criteria.

| Control | Bash Script | Python Script |
|---|---|---|
| AC-01 – SSH root login restriction | [Bash](../scripts/bash/test_ac01.sh) | [Python](../scripts/python/test_ac01.py) |
| LG-01 – Audit logging | [Bash](../scripts/bash/test_lg01.sh) | [Python](../scripts/python/test_lg01.py) |

The scripts retrieve system configurations, evaluate control requirements and generate timestamped test results.

## Testing Results

| Control ID | Manual Test | Bash | Python |
|---|---|---|---|
| AC-01 | FAIL | FAIL | FAIL |
| LG-01 | FAIL | FAIL | FAIL |

The automated baseline results were consistent with the independent manual assessments.

## Supporting Evidence

- [AC-01 Bash Results](../evidence/results/ac-01-bash-baseline.txt)
- [LG-01 Bash Results](../evidence/results/lg-01-bash-baseline.txt)
- [AC-01 Python Results](../evidence/results/ac-01-python-baseline.txt)
- [LG-01 Python Results](../evidence/results/lg-01-python-baseline.txt)

## Lessons Learned

- Translated ITGC requirements into executable testing logic.
- Developed a practical understanding of variables, conditional statements, exit codes and command execution.
- Learned to distinguish control failures from testing errors.
- Employed the use of AI-assisted learning to understand, develop and troubleshoot Bash and Python scripts.

In production, I would improve exception handling, evidence retention, centralized reporting and scheduled control monitoring.

## Outcome

Completed four foundational automation scripts and validated their baseline results. Remediation and positive-case retesting remain pending.

**Status: Completed**
