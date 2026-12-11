#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

export PATH="$HOME/.cyna/current/bin:/opt/homebrew/bin:$PATH"
test "$(cyna version 2>&1)" = "cyna 0.9.0" || { echo "Cyna 0.9.0 required" >&2; exit 1; }

git submodule update --init --depth 1 jdk

cyna check .
python3 scripts/release_gate.py --compiler "$(command -v cyna)"
