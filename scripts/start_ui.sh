#!/usr/bin/env bash
set -e
cd /home/auslander/AI_Projects/customer-engagement-engine
source .venv/bin/activate
streamlit run app/ui/dashboard.py
