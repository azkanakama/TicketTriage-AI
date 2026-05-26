#!/usr/bin/env bash
# Secret scan: fails closed if any high-confidence secret is detected.
set -u
set -o pipefail

PATTERN='ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----|bearer [A-Za-z0-9._-]{20,}'

HITS=$(grep -RInE "$PATTERN" . \
    --exclude-dir=.git \
    --exclude-dir=__pycache__ \
    --exclude="*.zip" \
    --exclude="secret_scan.sh" \
    2>/dev/null || true)

if [ -n "$HITS" ]; then
    echo "Secret scan FAILED: high-confidence secret pattern detected."
    echo "$HITS" | sed 's/=.*/=<REDACTED>/'
    exit 1
fi

# Sanity: any non-empty .env with real-looking values
if find . -maxdepth 3 -name ".env" -not -path "./.git/*" 2>/dev/null | grep -q .; then
    echo "Secret scan FAILED: committed .env file present."
    exit 1
fi

echo "Secret scan passed: no real credentials found."
