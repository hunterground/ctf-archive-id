#!/usr/bin/env bash
set -euo pipefail
make clean && make
file polycheck
strip polycheck || true
echo "Built polycheck"
