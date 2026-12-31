#!/bin/sh
set -e

mkdir -p /app/data /tmp/portfolio_django_cache
python manage.py migrate --noinput

exec gunicorn portfolio.wsgi:application \
    --bind "0.0.0.0:${PORT:-8080}" \
    --worker-class gthread \
    --workers "${GUNICORN_WORKERS:-2}" \
    --threads "${GUNICORN_THREADS:-4}" \
    --timeout "${GUNICORN_TIMEOUT:-60}" \
    --worker-tmp-dir /dev/shm \
    --max-requests 500 \
    --max-requests-jitter 50
