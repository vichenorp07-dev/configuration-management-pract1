#!/usr/bin/env bash
set -euo pipefail

cut -d: -f1 /etc/passwd | sort
