# Control Exceptions

## F-001 – SSH Root Login Restriction

- **Control:** AC-01
- **Expected:** Direct root SSH login disabled.
- **Observation:** PermitRootLogin is set to prohibit-password.
- **Risk:** Potential unauthorized privileged access and reduced accountability.
- **Technical cause:** SSH relies on its default root login configuration.
- **Recommendation:** Explicitly configure PermitRootLogin as no.
- **Owner:** Lab system administrator.
- **Status:** Open – pending remediation and retesting.

## F-002 – Linux Audit Logging

- **Control:** LG-01
- **Expected:** auditd installed, enabled and active.
- **Observation:** auditd is not installed or operational.
- **Risk:** Insufficient visibility into security-related system activities.
- **Technical cause:** Required auditd package is absent.
- **Recommendation:** Install, enable and start auditd.
- **Owner:** Lab system administrator.
- **Status:** Open – pending remediation and retesting.

## Assessment Limitation

These are point-in-time technical control exceptions.
Formal risk acceptance and historical operating effectiveness
were not assessed within this lab.
