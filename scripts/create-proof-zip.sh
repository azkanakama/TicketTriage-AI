#!/usr/bin/env bash
# Build proof zip for submission. Excludes .git, .env, generated reports, caches.
set -euo pipefail

ZIP_NAME="tickettriage-ai-proof.zip"
rm -f "$ZIP_NAME"

zip -r "$ZIP_NAME" \
    README.md \
    docs/ \
    reports/ \
    data/ \
    agents/ \
    scripts/ \
    requirements.txt \
    main.py \
    config.py \
    orchestrator.py \
    token_tracker.py \
    llm_provider.py \
    -x "*.env" "*.zip" "*/__pycache__/*" "*.pyc" "reports/generated_*.md" \
    > /dev/null

echo "Proof zip built: $ZIP_NAME"
ls -lh "$ZIP_NAME"
