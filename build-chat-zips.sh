#!/bin/sh
# Packs each skill as a ZIP for upload to Claude chat.
set -e
cd "$(dirname "$0")"
out="$PWD/chat-project"
rm -f "$out"/*.zip
cd .claude/skills
for s in iv-linkedin-post humanizer humanize-writing humanize-skills; do
  zip -qr "$out/$s.zip" "$s" -x '*.DS_Store' '*__pycache__*'
done
ls -1 "$out"
