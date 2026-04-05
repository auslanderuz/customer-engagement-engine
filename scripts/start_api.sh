#!/usr/bin/env bash
set -e
cd /home/auslander/AI_Projects/customer-engagement-engine
source .venv/bin/activate
uvicorn app.api.main:app --reload --host 0.0.0.0 --port 8000
