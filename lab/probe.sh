#!/usr/bin/env bash
# Exercise: make a missing order fail the check. Keep the time limit.
set -u
url="${1:?Usage: bash lab/probe.sh URL}"
curl -q --silent --show-error --max-time 3 --output /dev/null "$url"
