#!/bin/sh
# Rebuild everything in drafts/: the Word files (set in Roboto Slab and Open Sans, for Google Docs)
# and their PDF previews (made from copies set in Noto Serif and Noto Sans, which ship with LibreOffice).
# Needs Python 3 and LibreOffice. Run from anywhere: sh tools/build_all.sh
set -e
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
SOFFICE="${SOFFICE:-$(command -v soffice || echo /Applications/LibreOffice.app/Contents/MacOS/soffice)}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

python3 tools/build_v13.py drafts "$TMP/noto"    # page template + 2.1 chest pain example
python3 tools/build_plan.py drafts "$TMP/noto"   # cardinal presentations plan

# A throwaway LibreOffice profile, so this works even while LibreOffice is open.
"$SOFFICE" -env:UserInstallation="file://$TMP/profile" --headless \
  --convert-to pdf --outdir "$TMP/pdf" "$TMP"/noto/*.docx >/dev/null

for f in "$TMP"/pdf/*.pdf; do
  cp "$f" "drafts/$(basename "$f" .pdf) (preview).pdf"
done
echo "Rebuilt drafts/"
