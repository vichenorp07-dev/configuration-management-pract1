#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 DIRECTORY" >&2
    exit 1
fi

dir="$1"

if [[ ! -d "$dir" ]]; then
    echo "Error: directory not found: $dir" >&2
    exit 1
fi

while IFS= read -r -d '' file; do
    mime_type="$(file --brief --mime-type -- "$file")"

    # file(1) cannot reliably identify the type of an empty file,
    # поэтому для пустых файлов используем также распространённые
    # расширения текстовых файлов.
    case "$mime_type" in
        text/*)
            printf '%s\n' "$file"
            ;;
        application/octet-stream|inode/x-empty)
            case "$file" in
                *.txt|*.text|*.md|*.csv|*.log)
                    printf '%s\n' "$file"
                    ;;
            esac
            ;;
    esac
done < <(find "$dir" -type f -empty -print0)
