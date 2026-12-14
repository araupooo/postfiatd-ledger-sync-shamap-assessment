#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo "== verify committed manifest before regeneration =="
sha256sum -c evidence/SHA256SUMS
echo "== rerun harness =="
python3 harness/merkle.py | tee evidence/harness.log
sha256sum report.md README.md harness/merkle.py evidence/harness.log > evidence/SHA256SUMS
cat evidence/SHA256SUMS
sha256sum -c evidence/SHA256SUMS
echo "run_all=PASS"
