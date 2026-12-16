#!/bin/bash

# AC-01: Check whether direct root SSH login is disabled.

expected="no"

# Retrieve the SSH configuration
if ! ssh_config=$(sudo sshd -T); then
    echo "ERROR: Unable to retrieve SSH configuration"
    exit 2
fi

# Extract the root login setting
actual=$(echo "$ssh_config" | awk '$1 == "permitrootlogin" {print $2}')

# Check whether the setting was retrieved
if [ -z "$actual" ]; then
    echo "ERROR: Root login setting not found"
    exit 2
fi

# Display control testing information
echo "Control ID: AC-01"
echo "Test date: $(date -u)"
echo "Expected value: $expected"
echo "Actual value: $actual"

# Evaluate the control
if [ "$actual" = "$expected" ]; then
    echo "Result: PASS"
    exit 0
else
    echo "Result: FAIL"
    exit 1
fi
