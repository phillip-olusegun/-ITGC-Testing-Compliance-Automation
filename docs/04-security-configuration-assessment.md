# Phase 4 – Security Configuration Assessment

## Objective

Assess the security configuration of the AWS-hosted Ubuntu server, collect technical audit evidence and independently validate selected IT general controls.

## Lynis Assessment Results

| Metric | Result |
|---|---|
| Lynis version | 3.1.6 |
| Tests performed | 255 |
| Hardening index | 57/100 |
| Warnings | 1 |
| Suggestions | 45 |

The assessment identified potential weaknesses relating to patch management, SSH configuration and audit logging.

## Evidence Collection and Integrity

- Generated a baseline security assessment using Lynis.
- Generated and verified SHA-256 hashes of the original assessment files.
- Bash commands were used to extract relevant machine-readable evidence.
- Reviewed evidence quality and maintained version history using Git.

## Independent ITGC Testing

| Control ID | Expected Configuration | Actual Configuration | Result |
|---|---|---|---|
| AC-01 | Direct root SSH login disabled | prohibit-password | FAIL |
| LG-01 | auditd installed, enabled and active | Not installed or active | FAIL |

Both controls require remediation and subsequent retesting.

The assessment was limited to point-in-time technical configuration testing. Historical operating effectiveness 
and named administrator account usage were not independently assessed.

## Supporting Evidence

- [Lynis Baseline Extract](../evidence/raw/lynis-baseline-extract.dat)
- [AC-01 SSH Configuration](../evidence/raw/ac-01-ssh-config.txt)
- [LG-01 Audit Logging Status](../evidence/raw/lg-01-auditd-status.txt)

## Lessons Learned

- Security scanner results do not automatically establish control effectiveness.
- Independent testing against predefined criteria can identify additional control deficiencies.
- Bash scripting can be used to extract, process and evaluate technical evidence against pre - defined control requirements in order to support automated compliance assessments [audit-ready evidence].
- Evidence integrity and quality checks are essential to reliable audit conclusions.

## Outcome

Completed the baseline security assessment and identified two technical control deficiencies for automated testing, remediation and retesting.

**Status: Completed**
