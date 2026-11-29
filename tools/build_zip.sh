#!/usr/bin/env bash
# Package the skill for upload to claude.ai / Claude Desktop / ChatGPT.
# The ZIP's top-level entry is the skill folder (us-equity-research/SKILL.md), as both apps require.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_PARENT="$ROOT/plugins/us-equity-research/skills"
OUT="$ROOT/dist/us-equity-research.zip"
mkdir -p "$ROOT/dist"
rm -f "$OUT"
find "$SKILL_PARENT/us-equity-research" -type d -exec chmod 755 {} +
find "$SKILL_PARENT/us-equity-research" -type f -exec chmod 644 {} +
chmod 755 "$SKILL_PARENT/us-equity-research/scripts/"*.py
(cd "$SKILL_PARENT" && zip -rqX "$OUT" us-equity-research -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
echo "built $OUT"
