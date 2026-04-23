#!/usr/bin/env bash
set -euo pipefail

docker compose up -d
echo "Temporal gRPC: http://localhost:7233"
echo "Temporal UI:   http://localhost:8233"
