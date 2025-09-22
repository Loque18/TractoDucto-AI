#!/bin/bash
set -e  # stop if error

# Resolve project root (directory of this script)
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Activate virtual environment
source .venv/bin/activate

# Run batch process
python3 batch_process/main.py \
  --input api/db/dataset_latest.csv \
  --output api/db/dataset_latest.csv \
  --days=7

# Log success
echo "[$(date)] ✅ Batch process finished" >> "$PROJECT_DIR/cron_batch.log"
