#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
rm -f local/db.sqlite3
uv run python manage.py migrate --noinput
uv run python manage.py bootstrap_instance --with-demo
