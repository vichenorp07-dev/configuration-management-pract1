#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "Usage: $0 DIRECTORY EXTENSION" >&2
    echo "Example: $0 ./src c" >&2
    exit 1
fi

dir="$1"
extension="${2#.}"
archive="${extension}.tar"

if [[ ! -d "$dir" ]]; then
    echo "Error: directory not found: $dir" >&2
    exit 1
fi

mapfile -d '' files < <(find "$dir" -type f -name "*.${extension}" -print0)

if ((${#files[@]} == 0)); then
    echo "No files with extension .$extension found."
    exit 0
fi

tar -cf "$archive" -- "${files[@]}"
echo "Created: $archive"
