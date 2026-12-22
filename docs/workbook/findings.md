# Findings and exceptions log

Two technical control deficiencies identified, remediated and successfully retested. Closure is limited to the tested configuration requirements.

## Identified Control Deficiencies
| Finding ID   | Control ID   | Evidence ID         | Observed deviation                       | Risk / impact                                             | Severity   | Owner                    |
|--------------|--------------|---------------------|------------------------------------------|-----------------------------------------------------------|------------|--------------------------|
| F-001        | AC-01        | EV-01, EV-05, EV-06 | Direct root SSH login not fully disabled | Unauthorized privileged access and reduced accountability | Medium     | Lab system administrator |
| F-002        | LG-01        | EV-02, EV-07, EV-08 | Auditd not installed or operational      | Insufficient visibility into security activities          | Medium     | Lab system administrator |

Risk ratings are illustrative and reflect the scope of the lab environment.
Production assessments would consider business impact, likelihood,
asset criticality and compensating controls.

## Remediation, Retesting and Closure
| Finding ID   | Remediation                                   | Due date     | Status   | Exception approval / expiry   | Retest evidence / result                       |
|--------------|-----------------------------------------------|--------------|----------|-------------------------------|------------------------------------------------|
| F-001        | Configured PermitRootLogin no                 | Not assigned | Closed   | Not applicable                | EV-03, EV-09, EV-10 – PASS; closed 17 Dec 2026 |
| F-002        | Installed auditd; verified enabled and active | Not assigned | Closed   | Not applicable                | EV-04, EV-11, EV-12 – PASS; closed 17 Dec 2026 |

## Supporting Documentation

- [Evidence Register](evidence-register.md)
- [Automated Testing Results](automated-tests.md)
- [Detailed Audit Findings Register](../../findings/findings-register.md)
- [Control Exceptions](../../findings/control-exceptions.md)
- [Phase 6 – Findings, Exceptions and Remediation](../06-findings-and-remediation.md)
