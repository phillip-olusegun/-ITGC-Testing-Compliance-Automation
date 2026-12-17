# Audit Findings Register

## Scope

Point-in-time technical control assessment of an AWS-hosted Ubuntu server.

| Finding ID | Control ID | Finding | Risk Rating | Status |
|---|---|---|---|---|
| F-001 | AC-01 | Direct root SSH login not fully disabled | Medium | Closed |
| F-002 | LG-01 | Required Linux auditd service not installed or operational | Medium | Closed |


## Supporting Evidence

- [F-001 – SSH Configuration](../evidence/raw/ac-01-ssh-config.txt)
- [F-002 – Audit Logging Status](../evidence/raw/lg-01-auditd-status.txt)
- [Automated Baseline Results](../evidence/results/)

## Risk Assessment

Risk ratings are illustrative and based on the scope of the lab environment.
Production ratings would consider business impact, likelihood,
asset criticality and compensating controls.


## Remediation and Retesting

Both findings were remediated and successfully retested on 17 December 2026.

- [AC-01 Bash Retest](../evidence/results/ac-01-bash-post-remediation.txt)
- [AC-01 Python Retest](../evidence/results/ac-01-python-post-remediation.txt)
- [LG-01 Bash Retest](../evidence/results/lg-01-bash-post-remediation.txt)
- [LG-01 Python Retest](../evidence/results/lg-01-python-post-remediation.txt)

Closure is limited to the identified technical configuration deficiencies.
