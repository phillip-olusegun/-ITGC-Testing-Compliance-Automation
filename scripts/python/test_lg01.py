import subprocess
import sys
from datetime import datetime, timezone

# LG-01: Check whether auditd is installed, enabled and active.

# Check package installation
package = subprocess.run(
    ["env", "LC_ALL=C", "dpkg-query", "-W", "-f=${Status}", "auditd"],
    capture_output=True,
    text=True
)

installed = package.stdout.strip()

if package.returncode != 0:
    if "no packages found matching auditd" in package.stderr:
        installed = "not installed"
    else:
        print("ERROR: Unable to check package installation")
        sys.exit(2)

# Check automatic startup
enabled = subprocess.run(
    ["systemctl", "is-enabled", "auditd.service"],
    capture_output=True,
    text=True
).stdout.strip()

# Check operational status
active = subprocess.run(
    ["systemctl", "is-active", "auditd.service"],
    capture_output=True,
    text=True
).stdout.strip()

# Check for missing information
if not enabled or not active:
    print("ERROR: Unable to retrieve service status")
    sys.exit(2)

# Display audit evidence
print("Control ID: LG-01")
print("Test date:", datetime.now(timezone.utc).isoformat())
print("Installation status:", installed)
print("Automatic startup status:", enabled)
print("Operational status:", active)

# Evaluate all three control requirements
if (installed == "install ok installed"
        and enabled == "enabled"
        and active == "active"):
    print("Result: PASS")
    sys.exit(0)
else:
    print("Result: FAIL")
    sys.exit(1)
