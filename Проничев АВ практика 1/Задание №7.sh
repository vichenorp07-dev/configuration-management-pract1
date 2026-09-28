#!/usr/bin/env bash
set -euo pipefail

dir="${1:-.}"

if [[ ! -d "$dir" ]]; then
    echo "Error: directory not found: $dir" >&2
    exit 1
fi

declare -A first_file=()
declare -A groups=()

while IFS= read -r -d '' file; do
    hash="$(sha256sum -- "$file" | awk '{print $1}')"

    if [[ -n "${first_file[$hash]+x}" ]]; then
        groups["$hash"]+=$'\n'"$file"
    else
        first_file["$hash"]="$file"
        groups["$hash"]="$file"
    fi
done < <(find "$dir" -type f -print0)

for hash in $(printf '%s\n' "${!groups[@]}" | sort); do
    group="${groups[$hash]}"

    if [[ "$group" == *$'\n'* ]]; then
        printf 'Duplicate group (SHA-256: %s):\n' "$hash"
        printf '%s\n' "$group" | sed 's/^/  /'
        printf '\n'
    fi
done
