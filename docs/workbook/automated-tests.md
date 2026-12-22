# Automated technical tests

Baseline and post-remediation automated test results. AC-01 covers root login restriction only; LG-01 covers auditd installation and service status.

## Automated Control Test Results
| ID    | Evidence ID   | Command / source      | Expected                      | Actual                        | Result   | UTC timestamp       |
|-------|---------------|-----------------------|-------------------------------|-------------------------------|----------|---------------------|
| AC-01 | EV-05         | Bash – test_ac01.sh   | no                            | prohibit-password             | FAIL     | 2026-12-16 20:42:07 |
| AC-01 | EV-06         | Python – test_ac01.py | no                            | prohibit-password             | FAIL     | 2026-12-16 21:44:58 |
| LG-01 | EV-07         | Bash – test_lg01.sh   | Installed, enabled and active | Absent, inactive              | FAIL     | 2026-12-16 20:50:04 |
| LG-01 | EV-08         | Python – test_lg01.py | Installed, enabled and active | Absent, inactive              | FAIL     | 2026-12-17 15:19:45 |
| AC-01 | EV-09         | Bash – test_ac01.sh   | no                            | no                            | PASS     | 2026-12-17 19:01:08 |
| AC-01 | EV-10         | Python – test_ac01.py | no                            | no                            | PASS     | 2026-12-17 19:01:20 |
| LG-01 | EV-11         | Bash – test_lg01.sh   | Installed, enabled and active | Installed, enabled and active | PASS     | 2026-12-17 19:01:08 |
| LG-01 | EV-12         | Python – test_lg01.py | Installed, enabled and active | Installed, enabled and active | PASS     | 2026-12-17 19:01:20 |

## Evidence Traceability and Script Versions
| ID    | Evidence ID   | Asset alias   | Script version   | Run notes   |
|-------|---------------|---------------|------------------|-------------|
| AC-01 | EV-05         | LAB-01        | f86eaf3          | Baseline    |
| AC-01 | EV-06         | LAB-01        | d5233da          | Baseline    |
| LG-01 | EV-07         | LAB-01        | 6ff0b22          | Baseline    |
| LG-01 | EV-08         | LAB-01        | 98968a6          | Baseline    |
| AC-01 | EV-09         | LAB-01        | f86eaf3          | Retest      |
| AC-01 | EV-10         | LAB-01        | d5233da          | Retest      |
| LG-01 | EV-11         | LAB-01        | 6ff0b22          | Retest      |
| LG-01 | EV-12         | LAB-01        | 98968a6          | Retest      |

All four baseline script executions returned FAIL. Following
remediation, all four retest executions returned PASS,
demonstrating consistent results across Bash and Python.
