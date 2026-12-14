#!/bin/sh
set -eu
file=$(mktemp)
trap 'rm -f "$file"' EXIT
cp examples/deep.json "$file"
python3 -m src.main --vfs "$file" --script examples/stage3.txt
