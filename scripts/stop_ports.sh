#!/usr/bin/env bash
fuser -k 8000/tcp || true
fuser -k 8501/tcp || true
fuser -k 6333/tcp || true
fuser -k 6334/tcp || true
