#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

export PATH="$HOME/.cyna/current/bin:/opt/homebrew/bin:$PATH"
if [[ -n "${CYNA:-}" && "${CYNA}" == */* ]]; then
  cyna_dir="$(cd "$(dirname "$CYNA")" && pwd)"
  export PATH="$cyna_dir:$PATH"
fi
cyna_bin="${CYNA:-cyna}"
expected_version="${CYNA_EXPECT_VERSION:-0.9.4}"
test "$("$cyna_bin" version 2>&1)" = "cyna $expected_version" || { echo "Cyna $expected_version required" >&2; exit 1; }

git submodule update --init --depth 1 jdk

"$cyna_bin" check .
python3 scripts/release_gate.py --compiler "$(command -v "$cyna_bin")"
