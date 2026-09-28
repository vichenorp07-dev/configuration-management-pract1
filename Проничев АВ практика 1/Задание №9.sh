#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "Usage: $0 INPUT OUTPUT" >&2
    exit 1
fi

input="$1"
output="$2"

if [[ ! -f "$input" ]]; then
    echo "Error: input file not found: $input" >&2
    exit 1
fi

# Каждые четыре пробела заменяются одной табуляцией.
sed 's/    /\t/g' -- "$input" > "$output"
