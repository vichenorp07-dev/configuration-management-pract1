#!/usr/bin/env bash
set -euo pipefail

# /etc/protocols: номер протокола находится в первом поле.
# Выводим 5 строк с наибольшими номерами.
awk '
    /^[[:space:]]*#/ || NF < 2 { next }
    { print $1, $2 }
' /etc/protocols | sort -k1,1nr | head -n 5
