#!/bin/bash

# Evaluate selected findings from a Lynis report extract.

report="$1"

if [ ! -r "$report" ]; then
    echo "ERROR: Report unavailable"
    exit 2
fi

tests=$(grep '^tests_executed=' "$report" | cut -d= -f2- | tr '|' '\n')

for test_id in PKGS-7392 ACCT-9628; do
    if ! echo "$tests" | grep -Fxq "$test_id"; then
        echo "$test_id: NOT ASSESSED"
    elif grep -Eq "^(warning|suggestion)\[\]=$test_id\|" "$report"; then
        echo "$test_id: FAIL"
    else
        echo "$test_id: PASS"
    fi
done
