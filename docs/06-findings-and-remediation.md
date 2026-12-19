# Phase 6 – Findings, Exceptions and Remediation

## Objective

Document identified control deficiencies, implement corrective
actions and validate remediation through automated retesting.

## Remediation Activities

| Control | Initial Configuration | Remediation |
|---|---|---|
| AC-01 | PermitRootLogin prohibit-password | Configured PermitRootLogin no |
| LG-01 | auditd not installed | Installed auditd and verified service status |

SSH configuration was validated before deployment, and legitimate
SSH connectivity was verified afterwards.

## Retesting Results

| Control | Baseline | Bash Retest | Python Retest | Finding Status |
|---|---|---|---|---|
| AC-01 | FAIL | PASS | PASS | Closed |
| LG-01 | FAIL | PASS | PASS | Closed |

Both findings were closed on 17 December 2026 within the scope
of the technical configuration assessment.

## Supporting Deliverables

- [Audit Findings Register](../findings/findings-register.md)
- [Control Exceptions](../findings/control-exceptions.md)
- [AC-01 Post-Remediation Evidence](../evidence/raw/ac-01-ssh-config-post-remediation.txt)
- [LG-01 Post-Remediation Evidence](../evidence/raw/lg-01-auditd-post-remediation.txt)
- [Automated Retesting Results](../evidence/results/)

## Lessons Learned

- Control failures should be supported by reliable technical evidence.
- Configuration changes require validation before deployment.
- The closure of findings should be based on verified remediation.
- Automated retesting improves consistency and repeatability.

## Outcome

Both identified technical deficiencies were remediated and
successfully retested using the original Bash and Python scripts.

**Status: Completed**
