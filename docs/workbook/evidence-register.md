# Evidence Register

Register of technical audit evidence collected during baseline assessments,
automated control testing and post-remediation validation.
Sensitive original assessment files are retained privately.

## Evidence Collection and File References

| Evidence ID | Control ID | Asset alias | Collected UTC | Source / command | Evidence file | SHA-256 at collection |
|---|---|---|---|---|---|---|
| EV-01 | AC-01 | LAB-01 | 2026-12-16 | sshd -T | [SSH baseline configuration](../../evidence/raw/ac-01-ssh-config.txt) | Not recorded |
| EV-02 | LG-01 | LAB-01 | 2026-12-16 | dpkg-query; systemctl | [Auditd baseline status](../../evidence/raw/lg-01-auditd-status.txt) | Not recorded |
| EV-03 | AC-01 | LAB-01 | 2026-12-17 18:55:02 | sshd -T; systemctl | [SSH post-remediation configuration](../../evidence/raw/ac-01-ssh-config-post-remediation.txt) | Not recorded |
| EV-04 | LG-01 | LAB-01 | 2026-12-17 19:00:02 | dpkg-query; systemctl; auditctl | [Auditd post-remediation status](../../evidence/raw/lg-01-auditd-post-remediation.txt) | Not recorded |
| EV-05 | AC-01 | LAB-01 | 2026-12-16 20:42:07 | test_ac01.sh | [AC-01 Bash baseline](../../evidence/results/ac-01-bash-baseline.txt) | Not recorded |
| EV-06 | AC-01 | LAB-01 | 2026-12-16 21:44:58 | test_ac01.py | [AC-01 Python baseline](../../evidence/results/ac-01-python-baseline.txt) | Not recorded |
| EV-07 | LG-01 | LAB-01 | 2026-12-16 20:50:04 | test_lg01.sh | [LG-01 Bash baseline](../../evidence/results/lg-01-bash-baseline.txt) | Not recorded |
| EV-08 | LG-01 | LAB-01 | 2026-12-17 15:19:45 | test_lg01.py | [LG-01 Python baseline](../../evidence/results/lg-01-python-baseline.txt) | Not recorded |
| EV-09 | AC-01 | LAB-01 | 2026-12-17 19:01:08 | test_ac01.sh | [AC-01 Bash retest](../../evidence/results/ac-01-bash-post-remediation.txt) | Not recorded |
| EV-10 | AC-01 | LAB-01 | 2026-12-17 19:01:20 | test_ac01.py | [AC-01 Python retest](../../evidence/results/ac-01-python-post-remediation.txt) | Not recorded |
| EV-11 | LG-01 | LAB-01 | 2026-12-17 19:01:08 | test_lg01.sh | [LG-01 Bash retest](../../evidence/results/lg-01-bash-post-remediation.txt) | Not recorded |
| EV-12 | LG-01 | LAB-01 | 2026-12-17 19:01:20 | test_lg01.py | [LG-01 Python retest](../../evidence/results/lg-01-python-post-remediation.txt) | Not recorded |
| EV-13 | Multiple | LAB-01 | 2026-12-16 | Lynis | [Lynis baseline extract](../../evidence/raw/lynis-baseline-extract.dat) | Not recorded |
| EV-14 | Multiple | LAB-01 | 2026-12-17 | Lynis | [Lynis post-remediation extract](../../evidence/raw/lynis-post-remediation-extract.dat) | Not recorded |
| EV-15 | Multiple | LAB-01 | 2026-12-17 | evaluate_lynis.sh | [Lynis baseline evaluation](../../evidence/results/lynis-baseline-evaluation.txt) | Not recorded |
| EV-16 | Multiple | LAB-01 | 2026-12-17 | evaluate_lynis.sh | [Lynis post-remediation evaluation](../../evidence/results/lynis-post-remediation-evaluation.txt) | Not recorded |

### Evidence Integrity

SHA-256 integrity verification was performed on the original Lynis
assessment files and private evidence archive.

On 22 December 2026, a [SHA-256 manifest](../../evidence/SHA256SUMS)
was generated for all 16 published technical evidence files.
All files passed integrity verification.

To reproduce the verification, run the following from the repository root:

```bash
sha256sum -c evidence/SHA256SUMS
```

The manifest establishes an integrity reference from the date of
hash generation, not the original evidence collection date.

## Evidence Classification and Assessment Stage
| Evidence ID   | Data type       | Assessment stage / notes        |
|---------------|-----------------|-----------------------------|
| EV-01         | Text            | Baseline                    |
| EV-02         | Text            | Baseline                    |
| EV-03         | Text            | Retest                      |
| EV-04         | Text            | Retest                      |
| EV-05         | Text            | Baseline                    |
| EV-06         | Text            | Baseline                    |
| EV-07         | Text            | Baseline                    |
| EV-08         | Text            | Baseline                    |
| EV-09         | Text            | Retest                      |
| EV-10         | Text            | Retest                      |
| EV-11         | Text            | Retest                      |
| EV-12         | Text            | Retest                      |
| EV-13         | Structured text | Selected report data        |
| EV-14         | Structured text | Selected report data        |
| EV-15         | Text            | Baseline evaluation         |
| EV-16         | Text            | Post-remediation evaluation |
