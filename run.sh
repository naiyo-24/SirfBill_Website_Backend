#!/bin/bash
set -e

echo "Starting SirfBill Website Backend..."

if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# Start uvicorn server
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
