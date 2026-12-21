#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m unittest discover -s tests -p "test_*.py"
python3 style-guardian/lookup.py --selftest
python3 scripts/check_skills.py
