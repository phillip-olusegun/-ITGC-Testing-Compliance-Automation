# Evidence register

Add actual evidence only. Keep original evidence private if sensitive; publish sanitised copies.

| Evidence ID   | Control ID   | Asset alias   | Collected UTC       | Source / command                | File path                                              | SHA-256      |
|---------------|--------------|---------------|---------------------|---------------------------------|--------------------------------------------------------|--------------|
| EV-01         | AC-01        | LAB-01        | 2026-12-16 00:00:00 | sshd -T                         | evidence/raw/ac-01-ssh-config.txt                      | Not recorded |
| EV-02         | LG-01        | LAB-01        | 2026-12-16 00:00:00 | dpkg-query; systemctl           | evidence/raw/lg-01-auditd-status.txt                   | Not recorded |
| EV-03         | AC-01        | LAB-01        | 2026-12-17 18:55:02 | sshd -T; systemctl              | evidence/raw/ac-01-ssh-config-post-remediation.txt     | Not recorded |
| EV-04         | LG-01        | LAB-01        | 2026-12-17 19:00:02 | dpkg-query; systemctl; auditctl | evidence/raw/lg-01-auditd-post-remediation.txt         | Not recorded |
| EV-05         | AC-01        | LAB-01        | 2026-12-16 20:42:07 | test_ac01.sh                    | evidence/results/ac-01-bash-baseline.txt               | Not recorded |
| EV-06         | AC-01        | LAB-01        | 2026-12-16 21:44:58 | test_ac01.py                    | evidence/results/ac-01-python-baseline.txt             | Not recorded |
| EV-07         | LG-01        | LAB-01        | 2026-12-16 20:50:04 | test_lg01.sh                    | evidence/results/lg-01-bash-baseline.txt               | Not recorded |
| EV-08         | LG-01        | LAB-01        | 2026-12-17 15:19:45 | test_lg01.py                    | evidence/results/lg-01-python-baseline.txt             | Not recorded |
| EV-09         | AC-01        | LAB-01        | 2026-12-17 19:01:08 | test_ac01.sh                    | evidence/results/ac-01-bash-post-remediation.txt       | Not recorded |
| EV-10         | AC-01        | LAB-01        | 2026-12-17 19:01:20 | test_ac01.py                    | evidence/results/ac-01-python-post-remediation.txt     | Not recorded |
| EV-11         | LG-01        | LAB-01        | 2026-12-17 19:01:08 | test_lg01.sh                    | evidence/results/lg-01-bash-post-remediation.txt       | Not recorded |
| EV-12         | LG-01        | LAB-01        | 2026-12-17 19:01:20 | test_lg01.py                    | evidence/results/lg-01-python-post-remediation.txt     | Not recorded |
| EV-13         | Multiple     | LAB-01        | 2026-12-16 00:00:00 | Lynis                           | evidence/raw/lynis-baseline-extract.dat                | Not recorded |
| EV-14         | Multiple     | LAB-01        | 2026-12-17 00:00:00 | Lynis                           | evidence/raw/lynis-post-remediation-extract.dat        | Not recorded |
| EV-15         | Multiple     | LAB-01        | 2026-12-17 00:00:00 | evaluate_lynis.sh               | evidence/results/lynis-baseline-evaluation.txt         | Not recorded |
| EV-16         | Multiple     | LAB-01        | 2026-12-17 00:00:00 | evaluate_lynis.sh               | evidence/results/lynis-post-remediation-evaluation.txt | Not recorded |

| Evidence ID   | Data type       | Sanitisation / notes        |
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
