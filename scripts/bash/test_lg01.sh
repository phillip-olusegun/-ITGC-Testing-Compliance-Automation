#!/bin/bash

# LG-01: Check whether auditd is installed, enabled and active.

# Check package installation
if ! installed=$(LC_ALL=C dpkg-query -W -f='${Status}' auditd 2>&1); then
    if [[ "$installed" == *"no packages found matching auditd"* ]]; then
        installed="not installed"
    else
        echo "ERROR: Unable to check package installation"
        exit 2
    fi
fi

# Check service configuration and operational status
enabled=$(systemctl is-enabled auditd.service 2>/dev/null)
active=$(systemctl is-active auditd.service 2>/dev/null)

# Check for missing test information
if [ -z "$enabled" ] || [ -z "$active" ]; then
    echo "ERROR: Unable to retrieve service status"
    exit 2
fi

# Display control testing information
echo "Control ID: LG-01"
echo "Test date: $(date -u)"
echo "Installation status: $installed"
echo "Automatic startup status: $enabled"
echo "Operational status: $active"

# Evaluate all three control requirements
if [ "$installed" = "install ok installed" ] &&
   [ "$enabled" = "enabled" ] &&
   [ "$active" = "active" ]; then
    echo "Result: PASS"
    exit 0
else
    echo "Result: FAIL"
    exit 1
fi
