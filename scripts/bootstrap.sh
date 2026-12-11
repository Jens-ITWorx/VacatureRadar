#!/usr/bin/env bash
# Prepare a local development checkout: .env, dependencies, database, demo data, quality gate.
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p local media logs backups
created_env=0
if [[ ! -f .env ]]; then
  secret_key="$(uv run --no-project python -c 'import secrets; print(secrets.token_urlsafe(48))')"
  admin_password="$(uv run --no-project python -c 'import secrets; print(secrets.token_urlsafe(18))')"
  cat > .env <<ENV
DJANGO_SECRET_KEY=${secret_key}
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,testserver
DJANGO_CSRF_TRUSTED_ORIGINS=http://localhost:8080
DJANGO_TIME_ZONE=Europe/Brussels
DATABASE_URL=
REDIS_URL=redis://localhost:6379/0
CELERY_TASK_ALWAYS_EAGER=1
VACATURERADAR_ADMIN_USERNAME=admin
VACATURERADAR_ADMIN_PASSWORD=${admin_password}
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
MAILBOX_CREDENTIAL_KEYS=
IMAP_CONNECT_TIMEOUT_SECONDS=15
IMAP_MAX_MESSAGES_PER_POLL=200
IMAP_MAX_MESSAGE_BYTES=1000000
SOURCE_POLICY_MODE=strict
OLLAMA_ENABLED=0
ENV
  chmod 600 .env
  created_env=1
  echo "Lokale ontwikkel-.env aangemaakt (niet voor productie)."
fi

set -a
# shellcheck disable=SC1091
source .env
set +a

uv sync --all-groups
uv run python manage.py migrate --noinput
uv run python manage.py bootstrap_instance --with-demo
./scripts/verify.sh

echo "Bootstrap voltooid."
if [[ "$created_env" == "1" ]]; then
  echo "Lokale login: admin / wachtwoord staat in .env (VACATURERADAR_ADMIN_PASSWORD)."
fi
echo "Start: uv run python manage.py runserver 127.0.0.1:8080"
