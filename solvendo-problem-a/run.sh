#!/usr/bin/env sh
# Usage: ./run.sh register_a.csv register_b.csv matches.csv
set -e
if [ "$#" -ne 3 ]; then
  echo "usage: $0 register_a.csv register_b.csv matches.csv" >&2
  exit 2
fi
DIR="$(cd "$(dirname "$0")" && pwd)"
python3 "$DIR/src/reconcile.py" "$1" "$2" "$3"
