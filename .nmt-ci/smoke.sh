#!/usr/bin/env bash
# Local check before pushing. Run from the repo root: bash .nmt-ci/smoke.sh
set -e
test -f .nmt-ci/config.env && echo "PASS project config loads" || { echo "FAIL: copy .nmt-ci/config.env.example to config.env"; exit 1; }
test -f .github/workflows/ci.yml && echo "PASS workflow file present"
python3 .nmt-ci/scripts/validate_repo.py
git status -sb
