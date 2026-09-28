#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 PROGRAM" >&2
    exit 1
fi

src="$1"

if [[ ! -f "$src" ]]; then
    echo "Error: file not found: $src" >&2
    exit 1
fi

if [[ ! -x "$src" ]]; then
    echo "Error: program is not executable: $src" >&2
    exit 1
fi

name="$(basename -- "$src")"
dest="/usr/local/bin/$name"

if [[ $EUID -eq 0 ]]; then
    install -m 755 -- "$src" "$dest"
else
    sudo install -m 755 -- "$src" "$dest"
fi

echo "Registered: $dest"
