#!/usr/bin/env bash
set -e
docker run -d \
  --name customer-engagement-qdrant \
  -p 6333:6333 \
  -p 6334:6334 \
  qdrant/qdrant
