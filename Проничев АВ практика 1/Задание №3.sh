#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
    echo "Usage: $0 TEXT" >&2
    exit 1
fi

text="$*"
width=$(( ${#text} + 2 ))
border="+$(printf '%*s' "$width" '' | tr ' ' '-')+"

printf '%s\n' "$border"
printf '|%s|\n' "$text"
printf '%s\n' "$border"
