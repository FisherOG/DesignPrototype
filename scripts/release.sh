#!/bin/sh
# Rebuild dist/prototype-viewer.zip after changing the skill.
set -e
cd "$(dirname "$0")/.."
rm -f dist/prototype-viewer.zip
cd skills && zip -qrX ../dist/prototype-viewer.zip prototype-viewer -x '*.DS_Store' '*__pycache__*'
