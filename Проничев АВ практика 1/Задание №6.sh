#!/usr/bin/env bash
set -euo pipefail

dir="${1:-.}"

if [[ ! -d "$dir" ]]; then
    echo "Error: directory not found: $dir" >&2
    exit 1
fi

find "$dir" -type f \( -name '*.c' -o -name '*.js' -o -name '*.py' \) -print0 |
while IFS= read -r -d '' file; do
    case "$file" in
        *.py)
            pattern='^[[:space:]]*#'
            ;;
        *.c|*.js)
            pattern='^[[:space:]]*(//|/\*)'
            ;;
    esac

    if IFS= read -r first_line < "$file" && [[ "$first_line" =~ $pattern ]]; then
        printf 'COMMENT: %s\n' "$file"
    else
        printf 'NO COMMENT: %s\n' "$file"
    fi
done
