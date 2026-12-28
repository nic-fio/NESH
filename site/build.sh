#!/usr/bin/env bash
# Copyright (c) 2026 Nicola Fiorillo
# SPDX-License-Identifier: GPL-2.0-or-later
# build.sh - builds the website of NESH in site/public/. GitHub Actions
# (.github/workflows/site.yml) runs it and publishes the result on GitHub
# Pages, https://nic-fio.github.io/NESH/, at every push that changes the site,
# the manuals or the licences.
#
# The site: the landing page (site/landing/index.html), the two manuals and
# their assets from docs/, the licence as a page and the checksums of the
# current release (site/SHA256SUMS). The downloads are the files of the GitHub
# release: the landing page links them there.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=$ROOT/site/public
URL=https://nic-fio.github.io/NESH

rm -rf "$OUT"
mkdir -p "$OUT/assets/vendor"

cp "$ROOT/site/landing/index.html" "$OUT/index.html"
cp "$ROOT/docs/User Manual.html" "$ROOT/docs/Technical Manual.html" "$OUT/"
cp "$ROOT/docs/assets/vendor/"* "$OUT/assets/vendor/"
python3 "$ROOT/site/licence-page.py" "$ROOT/LICENSE.md" > "$OUT/licence.html"
# the earlier licences, linked from licence.html: their versions may still be
# used under them, at the user's choice
mkdir -p "$OUT/licences"
cp "$ROOT/LICENSE-PolyForm-Noncommercial-1.0.0" "$OUT/licences/LICENSE-PolyForm-Noncommercial-1.0.0.txt"
cp "$ROOT/LICENSE-0.3.0" "$OUT/licences/LICENSE-0.3.0.txt"
cp "$ROOT/LICENSE-0.2.1-and-earlier" "$OUT/licences/LICENSE-0.2.1-and-earlier.txt"

# canonical URL, link preview and a search-friendly title for each page
SEO=$ROOT/site/seo-head.py
python3 "$SEO" "$OUT/User Manual.html" "$URL/User%20Manual.html" \
    "NESH User Manual — commands and BASIC scripting for the UEFI shell" \
    "Every command of NESH, the New EFI Shell, and its BASIC scripting language, with examples: files, disks, UEFI variables, boot entries, PCI, SMBIOS, ACPI, network."
python3 "$SEO" "$OUT/Technical Manual.html" "$URL/Technical%20Manual.html" \
    "NESH Technical Manual — architecture and internals of the UEFI shell" \
    "How NESH, the New EFI Shell, is built: architecture, the BASIC interpreter, the UEFI platform layer, testing in QEMU and OVMF."
python3 "$SEO" "$OUT/licence.html" "$URL/licence.html" \
    "NESH licence: GPL-2.0-or-later" \
    "NESH is free software, under the GNU General Public License, version 2 or any later version."

# checksums of the files of the current release
cp "$ROOT/site/SHA256SUMS" "$OUT/"

# search engines and link previews
cp "$ROOT/site/og.png" "$OUT/og.png"
# Google Search Console ownership proof: must stay on the site
cp "$ROOT"/site/google*.html "$OUT/"
TODAY=$(date +%F)
{
    echo '<?xml version="1.0" encoding="UTF-8"?>'
    echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    for p in "" "User%20Manual.html" "Technical%20Manual.html" "licence.html"; do
        echo "  <url><loc>$URL/$p</loc><lastmod>$TODAY</lastmod></url>"
    done
    echo '</urlset>'
} > "$OUT/sitemap.xml"

echo "built $OUT:"
(cd "$OUT" && find . -type f -printf '  %p  %s bytes\n' | sort)
