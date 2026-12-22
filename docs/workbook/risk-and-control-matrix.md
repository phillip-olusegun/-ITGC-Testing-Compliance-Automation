# Risk and control matrix

Ten proposed controls; mappings are indicative, not full NIST compliance.

| ID    | Domain        | Control description                                                   | Risk                                                | Frequency           | Type                   | NIST 800-53 Rev 5   |
|-------|---------------|-----------------------------------------------------------------------|-----------------------------------------------------|---------------------|------------------------|---------------------|
| AC-01 | Access        | Direct root SSH login is disabled; administrators use named accounts. | Unauthorised privileged access; weak accountability | Continuous          | Preventive             | AC-6; IA-2          |
| AC-02 | Access        | Privileged access is approved before grant.                           | Unauthorised privileged access                      | Per grant           | Preventive             | AC-2                |
| AC-03 | Access        | Quarterly access reviews remove inappropriate access.                 | Excessive or obsolete access                        | Quarterly           | Detective / corrective | AC-2                |
| CM-01 | Change        | Production changes approved before implementation.                    | Unauthorised changes; disruption                    | Per change          | Preventive             | CM-3                |
| CM-02 | Change        | Production changes tested before deployment.                          | Defects or vulnerabilities in production            | Per change          | Preventive             | CM-3(2)             |
| BK-01 | Backup        | Backups performed according to approved schedule.                     | Data loss                                           | Daily (assumed)     | Recovery               | CP-9                |
| BK-02 | Backup        | Backup restoration tests performed periodically.                      | Inability to recover data                           | Quarterly (assumed) | Detective              | CP-9(1)             |
| PM-01 | Patch         | Security patches applied within established timelines.                | Exploitation of known flaws                         | Ongoing             | Preventive             | SI-2                |
| VM-01 | Vulnerability | Vulnerabilities remediated within agreed SLAs.                        | Prolonged exposure to vulnerabilities               | Ongoing             | Corrective             | RA-5                |
| LG-01 | Logging       | Linux audit service is enabled and running.                           | Insufficient visibility into system activity        | Continuous          | Detective              | AU-12               |

| ID    | Method                            |
|-------|-----------------------------------|
| AC-01 | Automated (root restriction only) |
| AC-02 | Manual                            |
| AC-03 | Manual                            |
| CM-01 | Manual                            |
| CM-02 | Manual                            |
| BK-01 | Manual                            |
| BK-02 | Manual                            |
| PM-01 | Manual                            |
| VM-01 | Manual                            |
| LG-01 | Automated                         |
