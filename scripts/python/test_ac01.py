import subprocess
import sys
from datetime import datetime, timezone

# AC-01: Check whether direct root SSH login is disabled.

expected = "no"
actual = ""

# Retrieve SSH configuration
result = subprocess.run(
    ["sudo", "sshd", "-T"],
    capture_output=True,
    text=True
)

if result.returncode != 0:
    print("ERROR: Unable to retrieve SSH configuration")
    sys.exit(2)

# Extract the root login setting
for line in result.stdout.splitlines():
    if line.startswith("permitrootlogin "):
        actual = line.split()[1]
        break

if not actual:
    print("ERROR: Root login setting not found")
    sys.exit(2)

# Display audit evidence
print("Control ID: AC-01")
print("Test date:", datetime.now(timezone.utc).isoformat())
print("Expected value:", expected)
print("Actual value:", actual)

# Evaluate the control
if actual == expected:
    print("Result: PASS")
    sys.exit(0)
else:
    print("Result: FAIL")
    sys.exit(1)
