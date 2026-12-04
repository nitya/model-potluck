#!/usr/bin/env bash
# Execute recipe notebooks in place (outputs are kept so the notebooks render on GitHub).
# Usage: tools/cook.sh day-09-food-court [day-10-...]
set -euo pipefail
cd "$(dirname "$0")/.."
for cid in "$@"; do
  echo "🍳 cooking $cid"
  .venv/bin/jupyter nbconvert --to notebook --execute --inplace \
    --ExecutePreprocessor.timeout=1800 --ExecutePreprocessor.kernel_name=python3 "recipes/$cid/$cid.ipynb"
done
