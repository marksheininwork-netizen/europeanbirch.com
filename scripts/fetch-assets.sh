#!/usr/bin/env bash
# Downloads every original image listed in assets-manifest.json into images/,
# byte for byte, from where the old Base44 site hosts them.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p images
jq -c '.[]' assets-manifest.json | while read -r row; do
  file=$(jq -r .file <<<"$row"); src=$(jq -r .source <<<"$row")
  echo "-> $file"
  curl -fsSL --retry 3 -o "$file" "$src"
  test -s "$file"
done
sha256sum images/* > images/SHA256SUMS
echo "All images downloaded."
