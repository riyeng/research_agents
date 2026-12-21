#!/bin/sh
set -eu
REVIEW_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
# Run from the Git repository root so local Streamlit secrets are found there.
cd "$REVIEW_DIR/.."
exec python3 -m streamlit run "$REVIEW_DIR/output_comparison_app/app.py" "$@"
